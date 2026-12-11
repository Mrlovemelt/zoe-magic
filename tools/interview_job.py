#!/usr/bin/env python3
"""Scaffold and check local interview jobs and verify the Zoe evidence archive."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import sys
import wave


ROOT = Path(__file__).resolve().parents[1]
APPEARANCE_MODES = {"invented", "real-likeness", "established-design", "offscreen"}


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def new_job(slug, projects_dir):
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
        raise ValueError("Use a lowercase slug such as night-market")
    job = load_json(ROOT / "templates/job.json")
    job["slug"] = slug
    directory = projects_dir / slug
    directory.mkdir(parents=True)
    try:
        (directory / "media").mkdir()
        shutil.copyfile(ROOT / "templates/interview.md", directory / "interview.md")
        write_json(directory / "job.json", job)
        (directory / "decisions.md").write_text("# Production decisions\n", encoding="utf-8")
    except OSError:
        shutil.rmtree(directory)
        raise
    return directory


def check_job(directory, stage):
    job = load_json(directory / "job.json")
    errors = []

    def record(value, label):
        if not isinstance(value, dict):
            errors.append(f"{label} must be an object")
            return {}
        return value

    def text_field(item, key, label=None, options=None, file=False):
        label = label or key
        value = item.get(key)
        if not isinstance(value, str) or not value.strip():
            errors.append(f"{label} is required")
        elif options is not None and value not in options:
            errors.append(f"{label} must be one of {', '.join(sorted(options))}")
        elif file and not (directory / value).is_file():
            errors.append(f"{label} file is missing: {value}")
        return value

    def records(value, label):
        if not isinstance(value, list) or not value:
            errors.append(f"{label} must contain at least one entry")
            return
        for number, item in enumerate(value, 1):
            prefix = f"{label}[{number}]"
            yield record(item, prefix), prefix

    job = record(job, "job")
    if type(job.get("version")) is not int or job["version"] != 1:
        errors.append("job.version must be 1")
    for key in ("slug", "title", "outcome"):
        text_field(job, key)
    if not (directory / "interview.md").is_file():
        errors.append("interview.md is missing")
    audio = record(job.get("audio"), "audio")
    text_field(audio, "source", "audio.source", file=True)
    text_field(audio, "provenance", "audio.provenance")
    text_field(audio, "useBasis", "audio.useBasis")
    delivery = record(job.get("delivery"), "delivery")
    ratio = text_field(delivery, "aspectRatio", "delivery.aspectRatio")
    if isinstance(ratio, str) and ratio.strip() and not re.fullmatch(r"[1-9][0-9]*:[1-9][0-9]*", ratio):
        errors.append("delivery.aspectRatio must be a positive ratio such as 9:16")
    mode = text_field(delivery, "mode", "delivery.mode", options={"raw-takes", "editable-timeline", "both"})
    if mode in ("editable-timeline", "both"):
        text_field(delivery, "timelineAudio", "delivery.timelineAudio", options={"original-master", "embedded-take"})

    seen_people = set()
    for person, prefix in records(job.get("people"), "people"):
        person_id = text_field(person, "id", f"{prefix}.id")
        if isinstance(person_id, str) and person_id.strip():
            if person_id in seen_people:
                errors.append(f"{prefix}.id is duplicated: {person_id}")
            seen_people.add(person_id)
        appearance = text_field(person, "mode", f"{prefix}.mode", options=APPEARANCE_MODES)
        if stage != "intake" and appearance in ("invented", "real-likeness", "established-design"):
            text_field(person, "anchor", f"{prefix}.anchor", file=True)
        if stage != "intake" and appearance == "real-likeness":
            text_field(person, "identityEvidence", f"{prefix}.identityEvidence", file=True)

    if stage == "intake":
        return errors

    text_field(audio, "master", "audio.master", file=True)
    text_field(audio, "cues", "audio.cues", file=True)
    look = record(job.get("look"), "look")
    text_field(look, "decision", "look.decision")
    text_field(look, "staging", "look.staging", file=True)
    text_field(look, "props", "look.props")

    if stage == "references":
        return errors

    seen_drafts = set()
    for draft, prefix in records(job.get("drafts"), "drafts"):
        draft_id = text_field(draft, "id", f"{prefix}.id")
        if isinstance(draft_id, str) and draft_id.strip():
            if draft_id in seen_drafts:
                errors.append(f"{prefix}.id is duplicated: {draft_id}")
            seen_drafts.add(draft_id)
        text_field(draft, "request", f"{prefix}.request", file=True)
        audio_mode = text_field(draft, "audioMode", f"{prefix}.audioMode", options={"recorded", "silent"})
        if audio_mode == "recorded":
            text_field(draft, "audioClip", f"{prefix}.audioClip", file=True)
            if not any(
                isinstance(draft.get(key), str) and draft[key].strip()
                for key in ("audioAssetId", "audioBinding")
            ):
                errors.append(f"{prefix}: provide audioAssetId or an explicit direct audioBinding")
        elif audio_mode == "silent" and any(draft.get(key) for key in ("audioClip", "audioAssetId", "audioBinding")):
            errors.append(f"{prefix}: clear audio fields on a silent draft")
        for still, still_prefix in records(draft.get("stills"), f"{prefix}.stills"):
            text_field(still, "path", f"{still_prefix}.path", file=True)
            text_field(still, "role", f"{still_prefix}.role")
            text_field(still, "excludes", f"{still_prefix}.excludes")

    return errors


def verify_archive(source_root):
    evidence = load_json(ROOT / "cases/evidence.json")
    checked = 0
    errors = []
    for record in evidence["files"]:
        path = source_root / record["path"]
        try:
            with path.open("rb") as stream:
                actual = hashlib.file_digest(stream, "sha256").hexdigest()
            if actual != record["sha256"]:
                errors.append(f"File SHA-256 mismatch: {record['path']}")
            tracked_copy = record.get("trackedCopy")
            if tracked_copy:
                with (ROOT / tracked_copy).open("rb") as stream:
                    copy_hash = hashlib.file_digest(stream, "sha256").hexdigest()
                if copy_hash != record["sha256"]:
                    errors.append(f"Tracked prompt SHA-256 mismatch: {tracked_copy}")
            pcm_sha = record.get("pcmSHA256")
            if pcm_sha:
                digest = hashlib.sha256()
                with wave.open(str(path), "rb") as reader:
                    while data := reader.readframes(65536):
                        digest.update(data)
                if digest.hexdigest() != pcm_sha:
                    errors.append(f"PCM SHA-256 mismatch: {record['path']}")
            checked += 1
        except (OSError, wave.Error, EOFError) as error:
            errors.append(f"{record['path']}: {error}")
    for record in evidence["folders"]:
        if not (source_root / record["path"]).is_dir():
            errors.append(f"Missing folder: {record['path']}")
    return checked, len(evidence["files"]), len(evidence["folders"]), errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    new = sub.add_parser("new", help="create a fresh local project")
    new.add_argument("slug")
    new.add_argument("--projects-dir", type=Path, default=ROOT / "projects")
    check = sub.add_parser("check", help="check local records at a production stage")
    check.add_argument("directory", type=Path)
    check.add_argument("--stage", choices=("intake", "references", "draft"), default="intake")
    archive = sub.add_parser("verify-archive", help="verify inventoried case files and folders")
    archive.add_argument("--source-root", type=Path, default=ROOT)
    args = parser.parse_args()

    try:
        if args.command == "new":
            print(new_job(args.slug, args.projects_dir))
            return 0
        if args.command == "check":
            errors = check_job(args.directory, args.stage)
            if not errors:
                print(f"{args.stage} records are complete")
        else:
            checked, total, folders, errors = verify_archive(args.source_root)
            if not errors:
                print(f"Verified {checked}/{total} files and {folders} workbench folders")
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")

    for error in errors:
        print(error, file=sys.stderr)
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
