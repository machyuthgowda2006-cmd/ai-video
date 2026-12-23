# TASK BOARD

**States:** `BACKLOG` | `READY` | `IN_PROGRESS` | `BLOCKED` | `REVIEW` | `APPROVED` | `COMPLETED`

| Task ID | Description | Assigned | Priority | Status | Input Files | Output Files | Dependencies | Verification |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `INIT-01` | Initialize shared `AI-CINEMATIC-STUDIO` directory tree & Git repo | Antigravity | P0 | `COMPLETED` | — | `README.md`, `PROJECT_RULES.md`, `PROJECT_STATUS.md`, `TASK_BOARD.md`, `CHANGELOG.md` | — | `git status` clean on `main` |
| `INIT-02` | Place original screenplay & 6 reference images into `source/` | Executive Producer | P0 | `IN_PROGRESS` | — | `source/movie_script/*`, `source/character_references/*` | `INIT-01` | All 6 refs + script readable |
| `TECH-01` | Audit Windows 11 + RTX 5050 (8GB VRAM) compatibility for video, image, TTS, lip-sync & FFmpeg | Claude Code | P1 | `READY` | `PROJECT_RULES.md` | `claude_code/reports/hardware_compatibility.md`, `claude_code/reports/model_comparison.md` | `INIT-01` | Verified local tool checks |
| `CRE-01` | Analyze full screenplay (acts, scenes, characters, dialogue, SFX/VFX, camera, lighting) | Antigravity | P1 | `BLOCKED` | `source/movie_script/*` | `preproduction/screenplay_analysis/screenplay_analysis.md`, `preproduction/scene_breakdown/scene_breakdown.md` | `INIT-02` | Covers all acts & scenes |
| `CRE-02` | Build Production Bible anchored to the 6 reference images | Antigravity | P1 | `BLOCKED` | `source/character_references/*`, `source/movie_script/*` | `production_bible/characters/character_bible.md`, `production_bible/locations/location_bible.md`, `production_bible/visual_style/visual_style_guide.md` | `INIT-02` | All 6 assets documented |
| `TECH-02` | Design & document technical architecture, MCP registry & installation guide | Claude Code | P1 | `BACKLOG` | `claude_code/reports/model_comparison.md` | `claude_code/reports/technical_architecture.md`, `claude_code/reports/installation_guide.md`, `claude_code/mcp/mcp_registry.md` | `TECH-01` | Prerequisites verified |
| `M1-01` | Create Scene 1 (*The Ashfall Observatory*) shot list & image/video prompts | Antigravity | P2 | `BLOCKED` | `preproduction/scene_breakdown/scene_breakdown.md`, `production_bible/*` | `preproduction/shot_lists/scene_01_shots.md`, `video_generation/prompts/scene_01_prompts.md` | `CRE-01`, `CRE-02` | Matches Scene 1 script |
| `M1-02` | Build & run Scene 1 Prototype pipeline (image/video, TTS, lip-sync, SFX, music, FFmpeg) | Claude Code | P2 | `BLOCKED` | `M1-01`, `source/character_references/*` | `editing/exports/scene_01_prototype.mp4`, `quality_control/reports/scene_01_qc.md` | `M1-01`, `TECH-02` | Playable 2.39:1 24fps clip |
| `M1-03` | Creative & continuity review of Scene 1 Prototype | Antigravity | P2 | `BLOCKED` | `editing/exports/scene_01_prototype.mp4` | `quality_control/continuity/scene_01_review.md` | `M1-02` | Executive Producer sign-off |
