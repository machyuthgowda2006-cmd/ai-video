# PROJECT ARCHITECTURE

Script and references → angle plan → stills (FLUX.2 klein 4B) → clips (Wan 2.2 5B) → lip-sync → upscale → assembly
(FFmpeg) → checks (`tools/verification/qc.py`) → approval. Voices, sound and music join at assembly.

The full design is in `claude_code/reports/technical_architecture.md`. Keep changes there, not here.
