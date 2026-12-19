---
name: roblox-automated-playtest-qa
description: Execute repeatable automated Playtest verification in Roblox Studio using MCP (start_stop_play, StudioTeleportGraceUntil, character_navigation, user_keyboard_input, get_console_output, and CameraBookmarks screen_capture) to guarantee zero runtime errors and intact core gameplay loops before declaring tasks complete.
---

# Roblox Automated Playtest & Regression QA Standard

Pair this skill with `roblox-visual-verification`. Visual inspection proves the scene *looks* right; automated Playtest QA proves the runtime *works* end-to-end with zero console errors.

## 1. Pre-Playtest Hygiene

1. Call `list_roblox_studios` -> `get_studio_state` to confirm Studio is in `Edit` mode.
2. Never leave leftover temporary test parts, preview NPCs, or debug lights in `Workspace` after QA.

## 2. Standard Playtest Verification Loop

1. **Start Playtest:** Call `start_stop_play` (`mode = "start_play"`), then wait until `get_studio_state` reports both `Server` and `Client` DataModels available.
2. **Audit Boot Console (Zero-Error Gate):** Call `get_console_output` immediately after spawn (~2–3s). Any red `Error` or unhandled exception in `ServerMain`, `Services.*`, or `StarterPlayerScripts.*` is a **hard fail** — fix before continuing.
3. **Safe Teleport for Targeted Area Tests:**
   Before moving the test character to any landmark (e.g., Warung Mbah Ningsih, `B18`, Pos Pantau), ALWAYS grant `AntiCheatService` teleport grace on the **Server** DataModel first:
   ```lua
   local Players = game:GetService("Players")
   local ServerStorage = game:GetService("ServerStorage")
   local plr = Players:GetPlayers()[1]
   ServerStorage:SetAttribute("StudioTeleportGraceUntil_" .. plr.UserId, os.clock() + 10)
   plr.Character:PivotTo(targetCFrame)
   ```
   *(Never skip `StudioTeleportGraceUntil_` or `AntiCheatService` will rubberband/kick the test character.)*
4. **Remember `execute_luau` Module Cache Isolation:**
   MCP `execute_luau` has its own `require()` cache separate from `ServerMain`. To inspect live service state, read **Player/Instance Attributes**, **Workspace state**, or fire existing **RemoteEvents** — do NOT expect `require(ObjectiveService)` inside `execute_luau` to return `ServerMain`'s in-memory table.
5. **Drive Real Interactions:**
   - Use `character_navigation` to walk through doorways, stairs, and triggers (confirms hitbox clearance & no snagging).
   - Use `user_keyboard_input` / `user_mouse_input` to test `E` prompts, flashlight toggle, crouch, camera inspect, seat entry/exit, and motorcycle controls.
   - Verify UI mutual exclusion (opening Dialogue/Inspect/Journal hides conflicting prompts & HUD cleanly).
6. **Capture Visual Evidence (CameraBookmarks):**
   Use `ServerStorage.CameraBookmarks` (when present) or a clean unobstructed 3/4 camera CFrame, call `screen_capture`, and inspect with `read_file`.
7. **Final Console Sweep & Clean Stop:**
   - Call `get_console_output` again after all interactions to confirm **zero runtime errors** and **zero runaway warnings**.
   - Call `start_stop_play` (`mode = "stop"`), confirm `Edit` mode, and only call `save_place` after all fixes pass cleanly.

## 3. Core Regression Matrix (Pick Relevant Checks)

| Change Area | Minimum Automated Checks |
| :--- | :--- |
| **New/Edited Service or Remote** | Boot console zero errors; valid call succeeds; malformed/spam call rejected safely without server error |
| **Door / Lock / Interior Building** | Walk through every doorway & stairwell via `character_navigation`; test locked rattle + unlocked open/close |
| **NPC / Dialogue / Cutscene** | Trigger prompt, verify player input/movement locked during sequence, verify clean unlock & UI restoration afterward |
| **Tool / Inventory / Flashlight / Camera** | Equip, activate, unequip, drop/pickup; confirm HUD matches Clean Indicator Rule |
| **Map Transition / Barrier** | Trigger boundary or transition; verify destination spawn, lighting preset, and zero rubberband |
| **Mobile UI / High-Latency Co-op** | Load built-in Studio MCP skills `rbx-device-simulator-lua` (phone/tablet safe areas) and `rbx-network-simulator` (3G/4G lag & `AntiCheatService` rubberband check) |
| **Heavy Area / VFX / New Zone** | Load built-in `rbx-perf-profiling` or `rbx-scene-analysis` alongside `roblox-performance-profiling` audit script |

## 4. Reporting QA Results
When finishing a verified change, report concisely:
- Which Playtest checks ran (area/interaction tested)
- Console status (`0 errors`)
- Visual verification outcome (including any issues caught and fixed)
