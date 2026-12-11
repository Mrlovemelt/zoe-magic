# Provider-neutral interview workflow

The workflow carries the brief, source audio, reference roles and approved shot plan from one tool to another. A provider-specific request maps those decisions into its own inputs, settings and approvals. Character-specific design and direction live independently in the [Zoe pack](../zoe/README.md).

| Skill | Output |
| --- | --- |
| [interview-intake-audio](skills/interview-intake-audio/SKILL.md) | Creative brief, source receipt, excerpt selection, audio master and cue ledger. |
| [interview-visual-references](skills/interview-visual-references/SKILL.md) | Evidence-bound character, environment, prop and staging references. |
| [interview-video-draft](skills/interview-video-draft/SKILL.md) | Timed prompt, [provider translation](skills/interview-video-draft/references/providers.md), pilot request and full native takes after authorization. |
| [interview-video-handoff](skills/interview-video-handoff/SKILL.md) | Playback checks, source integrity, soundtrack choice and editor handoff. |

Install just this workflow with `python3 tools/install_skills.py workflow` from the repo. For a new job, run `python3 tools/interview_job.py new my-interview` to create the creative brief and production record in `projects/my-interview/`.

## 1. Interview and lock the audio

Copy the recording into the job's local media directory and preserve the upload as received. Walk through the creative interview with the user. Read back the story, cast modes and what the user is free to invent. For a long recording, provide playable alternatives with exact ranges, narrative tradeoffs and clear join points. For a short supplied clip, confirm which version governs and identify any clipped starts or releases.

Probe the actual file. Prepare a decoded PCM working WAV at the intended rate and channel count. Log the decoding format and hash. Use source sample frames to prepare the master. List the dialogue and nonverbal events in edited-master time, with source ranges, method and uncertainty. Use overlapping entries for sounds and voices. Give each picture window its own continuous span. Finish on a complete sound or word and document any quiet handle separately from editorial content.

```sh
python3 tools/build_audio_edit.py path/to/edit.edl.json path/to/new-master.wav
```

The [case EDL](../cases/pulpo-ending.edl.json) shows the format. Each block is a PCM WAV path relative to the EDL and an inclusive start and exclusive end sample frame, or an explicit `silenceFrames` block. Match `sampleRate`, `channels` and `sampleWidth` across inputs. The tool writes a new WAV and a sibling receipt with exact PCM SHA-256 and frame counts. Use a separate encoding when an upload surface needs MP3. Keep its own hash and source offset.

## 2. Prove the people and the world

Make an independent decision for each role.

| Mode | Anchor | Review |
| --- | --- | --- |
| Invented | Creative design brief and selected original artwork | Does the same designed person survive neutral and speaking expressions, wardrobe changes and the necessary angles? |
| Real likeness | Authorized photos or other observed likeness evidence | Does the stylized design retain the individual's distinctive proportions and character? |
| Established design | User-selected prior depiction | Is the approved design intact after the requested material, wardrobe or pose change? |
| Offscreen | Audio and cue ledger | Can the audience understand whose turn this is without giving the line to a visible character? |

Label each input with its purpose and exclusions. A real photo can govern likeness or construction, a sculpt can govern facial design, and a different image can govern the paint or ink treatment. Produce the smallest set of references that answers what the draft needs. Use an empty location plate for layout, a paired location proof for scale and eyelines, and a prop detail for any hand action that must read. Mark proposed props and unseen construction as designs. Record the accepted proof, with rejected motifs and superseded revisions.

## 3. Upload and create an authorized draft

Check the selected provider's exact model, operation, inputs, file types, duration, audio control, draft flag and identity declarations. Save the relevant fields in the job's request receipt. For supported operations, upload the authorized standalone audio slice or pass it through the provider's native media input, and verify the binding, MIME type and destination. Record the file hash, asset ID or receipt, source/edit offsets and added quiet tail. Bind input labels by the provider's documented ordering, then check each label resolves. Use stills that serve the shot. Keep selected previous video takes as review records for the still-plus-audio workflow. [Provider translation and capability checks](skills/interview-video-draft/references/providers.md)

Prepare one representative draft that tests the hardest interaction. Use one timed audio ledger and describe where the cut should yield to phoneme onset or release. Specify staging and physical action, then guide camera and effects. Use local cue time for each independent take. Save prompt, settings, ordered reference IDs, receipt and output metadata. Keep quote, approval, submission, completion and actual charge as separate states. An approval that started a run is followed by reading that run. A repair targets the observed failure.

## 4. Review and hand off

Review original and generated audio separately. Check word completeness, speaker, timing and expression in playback. ASR and contact sheets are diagnostic evidence with stated limits. Measure media facts separately from creative acceptance. Check props and eyelines before and after cuts, and confirm the sound, visible cause, changing light and reaction line up. A successful draft can have an approved visual approach and unresolved dialogue.

Keep full provider files for reuse. If requested, set trims in the editor and use one picture clip at a time with centered proportional Fit to Frame. Generate a correctly framed pickup if the original shot does not show what the line needs. Explicitly choose original master or embedded generated audio for the edit. The choice to play generated audio can improve local sync while inheriting word changes. The choice to play the original protects the recording while leaving any visual drift to resolve in the cut. Preserve the independent original and generated audio paths either way.

Read back the saved edit. Inspect intended display coverage, mute states, in/out, active revision, and actual export duration. Look beyond the intended ending for parked selects or gaps. Check a test export at known transition and pickup times before declaring delivery complete.

## Record the next lesson

Keep the creative answers in `interview.md`, the job paths and role choices in `job.json`, and the feedback in `decisions.md`. For each decision record revision, observation or user feedback, evidence location, change, result, evidence limits and what the next project should inherit. A useful lesson survives without the brand, model name, or dialogue from the source case. A one-off preference belongs in its job.

### Local checks

`python3 tools/interview_job.py check projects/my-interview --stage intake` checks that the brief can move into audio work. Use `references` after the audio and look proof have been recorded, and `draft` after the exact requests and input assets have been prepared. A passing check confirms that the required local records are populated. Provider approval and creative judgment still come from the actual workflow.

In `job.json`, file paths are relative to the job folder or absolute. Appearance modes are `invented`, `real-likeness`, `established-design` and `offscreen`. A real-likeness entry has a separate `identityEvidence` file. A recorded draft has a local conditioning clip and either an `audioAssetId` or an `audioBinding` describing the direct provider input. A silent draft leaves the clip and binding fields blank. Enter `raw-takes`, `editable-timeline` or `both` for delivery. Timeline choices are `original-master` and `embedded-take`.

Original media, upload data, model receipts, timing ledgers and exported files may live under the ignored job directory. Record selected decisions in tracked text. Keep private attachments, signed URLs and credentials out of Git. If you need the original Zoe workbench on another machine, place it separately and pass its root to `verify-archive --source-root /path/to/workbench`.
