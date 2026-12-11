---
name: interview-intake-audio
description: Lead the creative interview and prepare the original recording for an animated interview. Use for new audio uploads, choosing excerpts, identifying speakers and timing original dialogue, sound events and reactions.
---

# Creative intake and audio

For a new project, use the repository's `tools/interview_job.py new <slug>` if the checkout is available. Otherwise start with a brief and a recording receipt. Ask only the questions the audio and client references cannot answer. Capture the creative objective, exact recording, preferred beats and what can be invented. Confirm the visual mode for each speaker with the client. A made-up appearance can still perform recorded audio. An unknown voice can stay offscreen with uncertain ownership documented.

1. Preserve and probe the uploaded original. Note provenance, duration, audio format and the basis for use. For longer interviews audition a few distinct arcs with plain-language tradeoffs, playable audio and exact joins. Keep a meaningful cause, reaction and recovery together. Resolve speaker changes from source evidence and mark uncertain attribution.
2. Decode to PCM and assemble the chosen ranges sample-exactly. The repository includes `tools/build_audio_edit.py` for this. Log zero-based inclusive source-in/exclusive source-out sample frames, edit offsets, silence and hashes. Preserve field sound, breaths, timing, pitch and gain unless the user requests specific audio changes. A clean endpoint and separately logged quiet tail protect the last word.
3. Map source, edited master and clip-local times separately. Use a single ledger with speakers, wording or event, time span, on/offscreen role, evidence method and uncertainty. Overlapping sound cues can overlap in the ledger. Keep continuous picture windows in a separate list. Approximate acoustic or ASR timing is guidance. Record whether an actual listening pass happened.
4. Deliver the locked master, cue ledger and optional upload derivative, with its hash and offsets. For an authorized provider upload, verify the destination and that the exact file is bound to an accepted audio input. Record the asset ID or direct media binding and the submitted file identity. Upload permission and permission to start generation are separate.
