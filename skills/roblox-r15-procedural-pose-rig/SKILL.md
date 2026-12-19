---
name: roblox-r15-procedural-pose-rig
description: R15 procedural posing, Motor6D joint math, Stepped Transform vs RenderStepped C0 split, Mbah elderly auto-hunch, Animator 64-track hygiene, Dynamic Head expression priority, and CustomFirstPerson head-shadow rules in Desa Jagad Liya (1996). Use whenever scripting player/NPC poses, tool holds, seating, vehicle riding, or custom animations.
---

# R15 Procedural Posing, Rigging & Animation Standard

Centralizes all hard-won R15 rigging rules for *Desa Jagad Liya* (1996) plus field-tested Roblox `Animator` traps so procedural poses work cleanly on the first try.

## 1. The Mandatory Animation Pipeline Split

Never mix player and NPC procedural joint channels:
- **Player Character Procedural Rigs** (`MotorcycleDriveController`, `WarungSweepController`, first-person tool poses):
  - Write **`Motor6D.Transform`** inside **`RunService.Stepped`** (runs right after Roblox's `Animator` evaluates and before physics/rendering, preserving base `C0`/`C1` offsets cleanly).
  - Never permanently mutate player `Motor6D.C0` unless you snapshot and restore the exact original `C0` on cleanup.
- **NPC Idle, Posture & Dialogue Posing** (`NpcExpressionController`):
  - Lerp **`Motor6D.C0`** inside **`RunService.RenderStepped`**.
  - When an NPC transitions to walking/running (`NpcBehaviorService` `Escort`/`Patrol`), play authentic R15 `AnimationTrack`s (`rbxassetid://10921244891` walk / `rbxassetid://10921261968` run) on the NPC's `Animator` scaled smoothly by horizontal speed, while keeping `C0` posture/head-look additive.

## 2. R15 Joint Axis Quick Reference

Standard R15 `Motor6D` local axes (`CFrame.Angles(pitchX, yawY, rollZ)`):
- **`Waist` (`LowerTorso -> UpperTorso`):** `-X` = lean forward (hunch), `+X` = lean back; `+Y` = twist left, `-Y` = twist right; `+Z` = tilt left.
- **`Neck` (`UpperTorso -> Head`):** `+X` = look up (compensates forward hunch), `-X` = look down; `+Y` = turn left, `-Y` = turn right.
- **`RightShoulder` / `LeftShoulder`:** `+X` = raise arm forward/up, `-X` = swing arm backward; `Z` = abduct/adduct arm outward/inward from torso (opposite sign Left vs Right).
- **`RightElbow` / `LeftElbow`:** `+X` = bend forearm upward toward chest (keep `0°..125°` to avoid wrist-through-bicep clipping).
- **`RightHip` / `LeftHip`:** `+X` = lift thigh forward (sitting ~`+80°..+90°`), `-X` = extend leg back.
- **`RightKnee` / `LeftKnee`:** `-X` = bend shin backward (sitting ~`-80°..-90°`).
- **Elderly / "Mbah" Auto-Hunch Baseline (`NpcExpressionController`):**
  Triggered automatically whenever NPC `Name`, `SpeakerKey`, or `DisplayName` contains `"mbah"` (case-insensitive) or `IsElderly == true`:
  - `Root -10°`, `Waist -28°`, `Hip +16°`, `Knee -26°`, `Ankle +10°`, Arm compensation `+26°`, `Neck +24°`.

## 3. Critical Roblox Animator & Rigging Traps

1. **`AnimationTrack` 64-Track Cap:** `Animator:LoadAnimation()` **always allocates a new track**. Cache per-Animator tracks or query `Animator:GetTrackByAnimationId()`, and `:Destroy()` permanently stopped tracks.
2. **Replication Rule:** Under a player's `Humanoid`, the owning client loads/plays tracks and Roblox replicates them; for **NPCs**, the `Animator` MUST be created on the server (server-played tracks replicate to all clients; client-created `Animator` tracks never replicate).
3. **Priority Ordering:** `Core < Idle < Movement < Action < Action2 < Action3 < Action4`. Never compare numeric enum values (`Core` = `1000`, `Idle` = `0`).
4. **Dynamic Head Overwrite Fix:** Default R15 Idle/Walk animations write `FaceControls` every frame. Apply `NpcExpressionController` face weights **after** Animator evaluation each frame, and verify in Play mode (not Edit).
5. **`StreamingEnabled` Lazy Joint Lookup:** Never cache a character's `Motor6D`s once in `CharacterAdded` and assume they stay valid — look up joints lazily if `nil` or unparented.
6. **First-Person Head Shadow Proxy (`CustomFirstPerson` / `FlashlightController`):** Local player `Head` and `Accessory` parts have `CastShadow = false` so the flashlight never self-shadows; `CustomFirstPerson` maintains client-only `Workspace._LocalHeadShadowProxy` behind `Camera.CFrame` to keep realistic cast shadows. Never re-enable `CastShadow` on local `Head` or delete `_LocalHeadShadowProxy`.
7. **Low-FPS Stability:** Clamp `dt = math.min(dt, 0.1)` and use frame-rate-independent smoothing `1 - math.exp(-speed * dt)` for all procedural pose lerps.

## 4. Mandatory Visual Verification
Any new pose, sitting slot, or tool grip MUST be verified via Play-mode `screen_capture` + `read_file` from a clear 3/4 side angle (checking limb clipping, feet on ground/footpegs, butt flush on seat, and hand-to-handle contact).
