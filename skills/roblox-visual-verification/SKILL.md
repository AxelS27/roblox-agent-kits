---
name: roblox-visual-verification
description: Mandatory visual verification workflow for any Roblox Studio visual, spatial, placement, pose, animation, lighting, or UI change. Always capture a live Studio screenshot (`screen_capture`) and inspect it with `read_file` BEFORE telling the user the task is done.
---

# Roblox Studio Mandatory Visual Verification

Never rely purely on coordinate math, raycast guesses, or "it should look fine" before telling the user a visual/spatial fix is complete.

## Hard Gate Rule
Before confirming **any** of the following changes as complete to the user:
- 3D placement / alignment (benches, seats, lamps, cords, canopy posts, props, buildings)
- Character or NPC poses, sitting slots, rigs, accessories, heights, or animations
- UI overlays, prompts, subtitles, waypoints, or letterbox framing
- Lighting, weather, or camera angles

You **MUST**:
1. **Stage the scene in Roblox Studio** (use Edit mode for static geometry/props, or Play mode with a live NPC/player for animations, seats, and UI).
2. **Aim the camera cleanly** at the exact subject from a clear, well-lit 3/4 or side angle (unobstructed by terrain or walls; check `ServerStorage.CameraBookmarks` first for standardized Map 1 / Village framing presets; add a temporary preview light in Play mode only if pitch dark, never save temp lights).
3. **Capture a screenshot** using the `Roblox_Studio` MCP `screen_capture` tool.
4. **Visually inspect the captured image** using `read_file` on the returned image path.
5. **Audit rigorously for defects:**
   - Clipping / interpenetration (wood slicing through limbs/torso, posts poking through roofs)
   - Floating objects (bulbs/cords ending in mid-air, feet floating off ground, butt floating above seat)
   - Wrong orientation (benches sideways, characters facing backward into walls/tables)
   - Unwanted UI clutter (wrong ProximityPrompt style, extra prompts appearing while sitting)
6. **If ANY defect is visible:** fix it immediately and **re-capture + re-inspect** until the screenshot is visually clean.
7. **Only AFTER the verified screenshot passes** (and any temporary preview NPC/light is cleaned up + `save_place` called), report completion to the user — and share/copy the verified screenshot into the artifact directory when helpful so the user can judge directly without having to Playtest every iteration.
