# AVN · Vegas Superfan

A short, vertical animated interview set at a Las Vegas adult convention. The comedic beat is the gap between the guest's cheerful confidence and Zoe's increasingly dry disbelief. The guest's video appearance is an original Vegas superfan character. His performance comes from the real recording. Zoe's early character art came from a written appearance description and was selected for the role without a photo input on that round.

The [video release](../videos/README.md) includes the 40.50s CGI export, the 36.47s clay technique study, and a 7.04s illustrated character beat. These preserve three distinct visual treatments for comparison.

## Creative decisions

- The user supplied `edit_drunk_tight.mp3` and selected two Midjourney designs recorded in `planning/production-plan.txt`. The designed guest has a lanky silhouette, amber aviators, loud dice/card outfit and cocktail. Zoe's selected artwork establishes the distinctive bow, single visible braid and geometric wardrobe. Its visible design takes priority over the historical prompt's two-braid wording.
- The original adult convention setting was a playful paper diorama with clothed background performers, odd signage and risograph colors. Its job was to support the exchange. A booth or column kept the two performers oriented. The guest's cocktail and Zoe's mic were separate props. The offscreen woman could draw a listener's glance but stays offscreen.
- The first plan considered a single take and four picture windows. The original clip is about 30.647s. The recorded provider reference limit was 30s for that model surface, so testing independent clips preserved the whole exchange without speeding it up. Output was vertical even when the references used a landscape sheet.
- The later audio edit kept the guest through “several beers,” omitted “Peace out,” and appended the compliments and shared laughter. That 36.468s master is its own editorial version. The original MP3 and the early 32.125s draft with model audio are different assets.

## What ran

| Pass | What changed | Result and lesson |
| --- | --- | --- |
| Still explorations | Riso sticker, vinyl toy and wardrobe variants from text. Selected stills became identity anchors for animation. | Approved artwork controls continuity. It supplies one useful view; side/rear design and neutral articulation need their own support when used. |
| Paper tests 01–03 | Tested staging, speech and texture across short samples. Test 03 used a prior style video. | The style video's old dialogue entered the new take. The corrected historical run silenced the style video and used the intended audio file. Some words still needed a listening check. |
| Paper tests 04–05 | Moved to stills plus a standalone MP3. Revised Zoe's under-eye texture and asked for more expressive face-led cutting. | Asset type was verified. Sampled frames showed broader performance and more even skin. Word recognition and waveform comparison found limits even when the major lines survived. |
| Three-part paper sequence | Sections A opening, B ideal-girl answer/interjection, C confession/sign-off. Complete provider frames and generated audio joined for the historical review. | 32.125s. The short final “No” was a possible omission. One sampled C frame showed Zoe alone during his answer. Review both the audio and the mouth assignment. |
| 3D passes 01 and 02 | Switched to sculpted 3D, with the 36.468s extended master. A pass clipped the end of a question and C opened against gray. Revised with in-location stills and one extra quiet second per condition file. | Corrected the proof's right-hand mic and removed gray boards from the revised motion inputs. The later proposal receipt does not by itself establish completion or final quality. |
| Clay study and video | Built clay characters, a casino-cake scene and graffiti setting, then produced the three-part version. | A shared still had the wrong mic hand. The assembled historical 36.468s preview used the original soundtrack. The PCM MOV hash matched the locked master, while mouth sync remained approximate. |

## Where to find the evidence

- Brief, original picks and timings: `PROMPTS.md`, `planning/production-plan.txt`, `planning/timing.json`, `planning/receipts/source-bindings.json`.
- [Versioned timing and offscreen cue example](avn-timing.json)
- Audio contamination and correction: `tests/paper-cut-03/audio-workflow-diagnosis.txt`, `tests/paper-cut-03/final-review.txt`. Signal comparison and limits: `tests/paper-cut-04-audio-first/audio-comparison.json` and `review.txt` in that folder.
- Paper QC: `tests/paper-cut-05-expressive/visual-review.txt`, `sequence/pass-01/review-notes.txt`.
- Sculpted and clay variations: `3d-pass-01/readme.txt`, `3d-pass-02/readme.txt`, `clay-pass-01/readme.txt`, `clay-video-pass-01/edit/qc.json`.
- [Exact historical prompts](prompts/README.md) · [Local inventory and hashes](evidence.json)
