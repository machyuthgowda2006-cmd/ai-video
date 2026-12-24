# PROJECT RULES

## 1. Source Material Authority
- The original screenplay (`source/movie_script/`) and the 6 primary reference images (`source/character_references/`) are the creative authority:
  1. **Kaelen Voss** — Main protagonist
  2. **Vaelith** — The Glass Oracle
  3. **Thornback** — Forest Guardian
  4. **Lord Malrik** — The Cinder King
  5. **Nyx-7** — Clockwork Raven
  6. **The Eclipse Reliquary** — Central magical artifact
- **Never change:** facial identity, costume design, character proportions, signature accessories, primary color palette, character relationships, or original story events.
- **Do not use Blender** or a traditional 3D animation pipeline.
- When anything is unclear, ask the Executive Producer rather than inventing a replacement.

## 2. Two-System Responsibility Split
> **2026-12-24, Executive Producer decision:** Antigravity is no longer used. A second Claude chat takes over its creative role and folders below. Its instructions are in `MASTER_PROMPT.md`.

- **Google Antigravity (Creative Director):** Owns `production_bible/`, `preproduction/`, `video_generation/prompts/`, `antigravity/`, and creative approval. Does not overwrite Claude Code's technical architecture or scripts.
- **Claude Code (Technical Director):** Owns `claude_code/`, `tools/`, technical pipelines (generation, voice, lip-sync, FFmpeg, QC). Does not alter the screenplay or approved character designs.

## 3. Shared Communication & Git Protocol
1. Communicate all state changes through `PROJECT_STATUS.md`, `TASK_BOARD.md`, and `CHANGELOG.md`.
2. Never silently overwrite the other system's work or edit the same file simultaneously.
3. Use Git branches for substantial independent changes; pull latest approved changes before dependent work.
4. Commit meaningful changes with descriptive messages.
5. Never commit API keys, passwords, tokens, or private credentials (use environment variables).
6. Document failed experiments, model versions, and generation settings.
7. Never claim an integration or pipeline works until verified by actual execution.

## 4. Approval Gates (Ask Executive Producer First)
- Spending money or using paid APIs.
- Uploading private files to external services.
- Downloading large models before checking RTX 5050 (8 GB VRAM) compatibility and disk space.
- Changing the screenplay, character references, or deleting source material.
