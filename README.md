# Zoe Magic · Interview video production

Two installable skill packs capture the lessons from the Zoe Nightingale animated interviews. Use the **workflow** on any interview. Use the **Zoe pack** when you need her sculpted 3D character, rendering style and performance.

| Start here | What it contains |
| --- | --- |
| [Provider-neutral workflow](workflow/README.md) | Four skills for creative intake and recorded audio, visual references, draft requests, and review and handoff. Use the same production brief with ZeroGen, Higgsfield MCP or CLI, or another provider whose model supports the needed references. |
| [Zoe 3D skill pack](zoe/README.md) | Three skills covering the approved character design, 3D prompt strategy, and audio-led performance and native camera movement. |
| [Current 3D videos](videos/README.md) | The Pulpo production benchmark and AVN CGI comparison. |
| [Archive](archive/README.md) | Earlier risograph, paper, claymation and illustration studies. |
| [Refinement and automation plan](docs/creative-direction.md) | How to verify the look across shots before automating audio prep, request building and verification. |

## Install

Use Python 3.11 or later. This installs both packs in your personal Codex skills directory.

```sh
git clone https://github.com/Mrlovemelt/zoe-magic.git
cd zoe-magic
python3 tools/install_skills.py
```

Pass `workflow` or `zoe` to install just that pack. For a project-specific install, run `python3 tools/install_skills.py --dest /path/to/project/.agents/skills`. The installer copies the skill folders and their references, and reports any existing names. In a new session, try `$interview-intake-audio` for a new recording or `$zoe-3d-character` for the character setup.

## Cases and evidence

- [El Pulpo Mecanico](cases/pulpo.md) follows Duane Flatmo's recognizable stylized likeness, Zoe's established 3D character, and documentary references for the sculpture.
- [AVN / Vegas Superfan](cases/avn.md) follows an original guest design performing the recorded interview, with multiple render and audio approaches.
- [Shared lessons](docs/lessons.md) records the failure modes, and the [workbench index](cases/evidence.json) records historical source paths and hashes. A checkout includes the skills, selected stills and prompts. The four MP4s are [release downloads](https://github.com/Mrlovemelt/zoe-magic/releases/tag/video-study-v1). Reproducing a past edit requires its original workbench files.
