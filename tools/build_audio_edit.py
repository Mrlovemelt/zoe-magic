#!/usr/bin/env python3
"""Assemble a new PCM WAV from an explicit sample-index EDL."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile
import wave


CHUNK_FRAMES = 65536


def frame_count(value, minimum=0):
    return type(value) is int and value >= minimum


def append_block(writer, block, edl_dir, pcm_format, master_hash):
    rate, channels, width = pcm_format
    frame_width = channels * width
    block_hash = hashlib.sha256()

    def append_frames(data):
        writer.writeframesraw(data)
        master_hash.update(data)
        block_hash.update(data)

    if "silenceFrames" in block:
        if any(key in block for key in ("path", "startFrame", "endFrame")):
            raise ValueError("A silence block cannot also select source audio")
        count = block["silenceFrames"]
        if not frame_count(count):
            raise ValueError("silenceFrames must be a nonnegative integer")
        for offset in range(0, count, CHUNK_FRAMES):
            append_frames(bytes(min(CHUNK_FRAMES, count - offset) * frame_width))
        receipt = {"silenceFrames": count}
    else:
        source = (edl_dir / block["path"]).resolve()
        with wave.open(str(source), "rb") as reader:
            if (reader.getframerate(), reader.getnchannels(), reader.getsampwidth()) != pcm_format:
                raise ValueError(f"Source PCM format mismatch: {source}")
            start = block.get("startFrame", 0)
            end = block.get("endFrame", reader.getnframes())
            if not frame_count(start) or not frame_count(end) or not start < end <= reader.getnframes():
                raise ValueError(f"Invalid exclusive frame range: {source}")
            count = end - start
            reader.setpos(start)
            for offset in range(0, count, CHUNK_FRAMES):
                chunk = min(CHUNK_FRAMES, count - offset)
                data = reader.readframes(chunk)
                if len(data) != chunk * frame_width:
                    raise ValueError(f"Truncated source PCM: {source}")
                append_frames(data)
        receipt = {"path": block["path"], "startFrame": start, "endFrameExclusive": end}

    return {**receipt, "frames": count, "pcmSHA256": block_hash.hexdigest()}


def assemble(edl_path, output):
    edl_path, output = Path(edl_path).resolve(), Path(output).absolute()
    receipt_path = output.with_suffix(".receipt.json")
    if output.suffix.lower() != ".wav":
        raise ValueError("Use a .wav output path")
    for destination in (output, receipt_path):
        if destination.exists() or destination.is_symlink():
            raise FileExistsError(f"Use a new output path: {destination}")

    edl = json.loads(edl_path.read_text(encoding="utf-8"))
    rate, channels, width = edl["sampleRate"], edl["channels"], edl["sampleWidth"]
    if not frame_count(rate, 1) or not frame_count(channels, 1) or type(width) is not int or width not in (2, 3, 4):
        raise ValueError("Use positive rate/channels and signed 16/24/32-bit PCM")
    expected = edl.get("expectedFrames")
    if expected is not None and not frame_count(expected, 1):
        raise ValueError("expectedFrames must be a positive integer")

    output.parent.mkdir(parents=True, exist_ok=True)
    master_hash = hashlib.sha256()
    with tempfile.TemporaryDirectory(dir=output.parent) as staging:
        staged_wav = Path(staging) / "master.wav"
        staged_receipt = Path(staging) / "receipt.json"
        with wave.open(str(staged_wav), "wb") as writer:
            writer.setnchannels(channels)
            writer.setsampwidth(width)
            writer.setframerate(rate)
            blocks = [
                append_block(writer, block, edl_path.parent, (rate, channels, width), master_hash)
                for block in edl["blocks"]
            ]

        frames = sum(block["frames"] for block in blocks)
        if frames == 0 or (expected is not None and frames != expected):
            raise ValueError("Output frame count is empty or disagrees with the EDL")

        receipt = {
            "output": str(output), "sampleRate": rate, "channels": channels,
            "sampleWidth": width, "frames": frames, "seconds": frames / rate,
            "pcmSHA256": master_hash.hexdigest(), "blocks": blocks,
        }
        staged_receipt.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
        os.link(staged_wav, output)
        try:
            os.link(staged_receipt, receipt_path)
        except OSError:
            output.unlink()
            raise
    return receipt


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("edl", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        receipt = assemble(args.edl, args.output)
    except (OSError, KeyError, ValueError, TypeError, AttributeError, wave.Error, EOFError) as error:
        parser.exit(1, f"Audio edit failed: {error}\n")
    print(json.dumps(receipt, indent=2))
