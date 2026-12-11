# Prepare the provider request

Keep the creative recipe in role names and clip-local time. For each run, map it into the selected workspace, exact model/version and operation. The capability checks below apply equally when an MCP, CLI or UI drives generation.

| Required by the recipe | Check in the current provider |
| --- | --- |
| Independent scene stills | Image reference slots, accepted MIME types, asset scope and whether each input is a guide, fixed frame or style reference. |
| Recorded dialogue | Standalone audio reference support for this operation, allowed durations and audio codec, and the difference between conditioning and an output-audio toggle. |
| Native framing and takes | Accepted aspect ratio, resolution, source duration, handle limits and any distinct draft mode. |
| Known person | The required reference declaration and upload route. Use only authorized images and audio. |
| Reproducible runs | Exact model, ordered inputs, prompt, settings, estimate, approval state, run ID, status, output IDs, native metadata and actual cost if available. |

## ZeroGen MCP

The historical Zoe runs used ZeroGen's Seedance reference-to-video operation with still images and a standalone MP3. Discover the exact current operation and load its model guidance. Verify project and asset membership, reference slot names, ordering and any real-person declaration. Keep proposal approval and run status distinct. The old label syntax and draft settings belong to their saved requests. [Historical source receipts index](https://github.com/Mrlovemelt/zoe-magic/blob/main/cases/evidence.json)

## Higgsfield MCP or CLI

Select the authorized workspace, check the tools exposed to that connection and inspect the exact model contract. Start from Higgsfield's current guidance for authorization and compatible media. Its official skills document an audio-reference route for Seedance 2.5 in omni-reference mode on the CLI. Confirm standalone audio and the same input combination in the connected MCP before assuming CLI parity. This is a documented provider route with no completed Zoe pilot on this connection. [Higgsfield integration guide](https://higgsfield.ai/enterprise-help-center/platform/integrations) · [Higgsfield media inputs](https://github.com/higgsfield-ai/skills/blob/main/higgsfield-generate/references/media-inputs.md)

## Another model or provider

Follow the same capability checks. When the exact operation cannot condition on original audio, use a scene or performance proof with the appropriate audio expectations, or select another operation for dialogue. When a tool offers generated speech or an output audio toggle, confirm what that control actually does. Keep the source PCM separate. Verify any claim of passthrough against the returned soundtrack and inspect articulation in playback.

Start with a short pilot using the same approved stills and cue ranges when comparing providers. Record where each provider needs a different binding, duration, input encoding or approval. Change the provider adapter without changing the locked scene and character brief unless the creative test calls for it.
