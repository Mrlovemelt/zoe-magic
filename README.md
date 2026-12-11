# Zoe Magic · Interview video production

This repository turns two animated Zoe Nightingale interviews into a reusable workflow. It starts with a creative interview and the recording, then covers excerpt selection, character design, environment and props, draft generation, review, and editor handoff.

## Start a new interview

The local tools use Python 3.11 or later and the standard library.

```sh
python3 tools/interview_job.py new my-interview
python3 tools/interview_job.py check projects/my-interview --stage intake
```

Open the generated `interview.md` for the creative conversation and `job.json` for the production record. Put a copy of the source recording in the job's local `media/` directory and record its path. [Workflow and commands](docs/workflow.md)

## Use the right character approach

| Case | Character approach | What it teaches |
| --- | --- | --- |
| [AVN / Vegas Superfan](cases/avn.md) | An original, invented guest design performs the recorded guest's words. Zoe uses a selected host design developed initially from a written description. | Build continuity from approved art, keep the offscreen speaker offscreen, and compare paper, clay and CGI treatments without conflating styles with identities. |
| [El Pulpo Mecanico](cases/pulpo.md) | Duane Flatmo is a recognizable, stylized likeness. Zoe retains her approved CGI identity. The real sculpture has its own documentary reference. | Separate likeness, rendering and physical construction. Stage a credible cause and reaction, then give the editor full takes and an explicit soundtrack choice. |

[Lessons shared across interviews](docs/lessons.md) · [Evidence and media inventory](cases/evidence.json)

## Use the skills

| Stage | Skill | Output |
| --- | --- | --- |
| Creative interview and audio | [interview-intake-audio](.agents/skills/interview-intake-audio/SKILL.md) | Brief, source receipt, auditions or locked audio, cue ledger |
| Characters, location and props | [interview-visual-references](.agents/skills/interview-visual-references/SKILL.md) | Evidence-bound reference pack and visual proof |
| Prompt and generation | [interview-video-draft](.agents/skills/interview-video-draft/SKILL.md) | Versioned recipe, run receipt and full raw takes when authorized |
| Review and delivery | [interview-video-handoff](.agents/skills/interview-video-handoff/SKILL.md) | Reviewed media index, soundtrack decision, editable handoff when requested |

## Repository and media

Git tracks the playbook, reusable tools, case evidence and selected historical prompts. The original production folders and media remain in the workbench alongside the repo. The inventory locates the key files and records hashes for the inspected evidence. A checkout contains the workflow and case notes. Reproducing a past edit also requires access to its original workbench files. Historical provider IDs and receipts describe past runs and approvals.

```sh
python3 tools/interview_job.py verify-archive
```
