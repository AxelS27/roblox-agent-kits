# roblox-agent-kits

Curated AI Agent Skills for **Blender 5.x → Roblox Studio** 3D asset production, environment modeling, UV-guided texturing, map blockout, stylized art direction, and visual verification.

Compatible with **Antigravity**, **Claude Code**, **Codex**, and **Cursor** (`skills/<name>/SKILL.md`).

## Included Skills (11)

### 3D Modeling, Texturing & Optimization (Blender)
| Skill | Purpose |
| :--- | :--- |
| [`blender-image-to-3d`](skills/blender-image-to-3d/SKILL.md) | 10-phase reference-to-3D pipeline with `ruler_overlay.py`, `find_ref_cam.py` auto camera calibration, `--mode partid`, Red/Blue `compose_review.py` diff + left/right band deltas, Blender 5.0–5.3 API notes, baking, validation, and GLB/FBX roundtrip |
| [`blender-modular-kit-recipe`](skills/blender-modular-kit-recipe/SKILL.md) | Deterministic Python (`bpy`) procedural modular kits & enterable Roblox buildings, R15 clearances, Z-fighting audit, Cycles PBR baking, and Roblox handoff limits checklist |
| [`reference-modeling`](skills/reference-modeling/SKILL.md) | Precision hard-surface polygon modeling via BlenderMCP with `trace_profile.py` contour tracing, `sdf_mesher.py`, `extent_profile.py`, `zoom_region.py`, and metric-driven critique loops |
| [`game-asset-modeling`](skills/game-asset-modeling/SKILL.md) | Engine-ready game asset budgets, LODs, collision proxies, pivots, UVs, and glTF validation |
| [`uv-guided-texturing`](skills/uv-guided-texturing/SKILL.md) | AI image-model texturing conditioned on real mesh UV layouts, geometry edge guides, and style references |
| [`lowpoly-tree-generation`](skills/lowpoly-tree-generation/SKILL.md) | Species-specific optimized Blender trees with branching skeletons, joined bark, cutout leaf cards, and canopy normals |
| [`environment-artist`](skills/environment-artist/SKILL.md) | Modular environment art, terrain, vegetation, architecture, and scene composition in Blender via MCP |

### Roblox Studio Production & Verification
| Skill | Purpose |
| :--- | :--- |
| [`roblox-intent-layer`](skills/roblox-intent-layer/SKILL.md) | Build and maintain game-specific `AGENTS.md` context for Roblox Studio projects via Roblox MCP |
| [`roblox-map-grid-blockout`](skills/roblox-map-grid-blockout/SKILL.md) | Strict grid map planning and gray-box blockout in Roblox Studio for lanes, sightlines, timing, and cover |
| [`roblox-stylized-art-direction`](skills/roblox-stylized-art-direction/SKILL.md) | Cohesive stylized art direction across textures, Roblox Studio Lighting, set dressing, and 6-face skybox framing |
| [`roblox-visual-verification`](skills/roblox-visual-verification/SKILL.md) | Mandatory live `screen_capture` visual verification workflow after any Studio spatial, lighting, pose, or UI change |

## Quick Install

Copy `skills/` into your project's `.agents/skills/` (or global `~/.agents/skills/`), or install via:

```bash
npx skills add AxelS27/roblox-agent-kits
```
