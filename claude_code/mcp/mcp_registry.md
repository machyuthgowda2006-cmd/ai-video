# MCP Registry

**Task:** `TECH-02`
**Author:** Claude Code
**Checked:** 2026-12-23 with `claude mcp list` and this session's tool list

The film pipeline needs **no MCP server**. It runs on local scripts, so it keeps working if a
connector is offline. "Connected" means the server answered; it does not mean its tools were tested here.

| Server | State | Use in this project |
| :--- | :--- | :--- |
| playwright, markitdown, docling | Connected | None planned |
| context7 | Needs sign-in | Optional: current library documentation |
| 21st | Needs sign-in or approval | None: user-interface components |
| apify, mem0 | Needs sign-in | None |
| higgsfield | Needs sign-in on the command line; also offered as an app connector | **Do not use without the owner's approval:** runs on credits and uploads artwork |
| Blender, rust-blender | Available | **Not allowed:** `PROJECT_RULES.md` rules out Blender |
| Canva, Figma, Google, Slack, Notion, Asana | App connectors | None. Uploading project files needs approval |

## Considered for later

| Server | Decision |
| :--- | :--- |
| `artokun/comfyui-mcp` (MIT) | Reconsider once ComfyUI is stable. `video_benchmark.py` already uses ComfyUI's own API |
| Paid voice or video servers (ElevenLabs, Modal-hosted LTX) | Rejected: they cost money |

## Rules for adding one

1. The owner approves anything that costs money or uploads project files.
2. Record its source, licence and version here.
3. Test it before writing that it works.
4. Keep keys in environment variables, never in Git.
