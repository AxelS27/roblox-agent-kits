---
name: roblox-horror-ai-stealth
description: Design and implement fair, reliable horror AI entities, HorrorDirector paranoia pacing, PathfindingService navigation through narrow Indonesian village interiors, sensory detection (sight/sound), and stealth hiding mechanics in Roblox Studio. Use when building HorrorDirectorService, NpcBehaviorService escort/patrol, stalker/chase entities, or hiding/QTE systems.
---

# Roblox Horror AI, Stealth & HorrorDirector Standard

Governs all autonomous entities, escorts, and atmospheric threat systems for *Desa Jagad Liya* (1996) per [docs/exploration-design.md](../../../docs/exploration-design.md).

## 1. The 80/20 HorrorDirector Pacing Rule

Never spam jump scares or constant chases — dread dies when danger becomes predictable.
- **80% Paranoia (Non-Lethal):** Distant watchers that vanish when looked at for >0.8s, phantom footsteps behind walls/plafon, indoor poltergeist door creaks or bulb flickers, outdoor audio traps, client-local co-op hallucinations (only 1 of 2–4 players hears a whisper or sees a silhouette).
- **20% Real Threat (Lethal / Chase):** Scripted or director-triggered encounters (Penari Merah, Penunggu Sawah, Abdi Kraton, Penunggu Makam) with clear cooldowns and tension release valleys.
- **Cooldowned Intensity Budget:** Track `tension` (`0..1`) and per-category cooldowns on the server. After a peak scare or chase escape, enforce a minimum breather window (`>= 35–60s`) before the next major beat.
- **Cutscene & Dialogue Protection:** Suppress all `HorrorDirector` scares and ambient stalkers whenever ANY target player has active dialogue, inspect UI, or cutscene lock attributes.

## 2. Navigation & Pathfinding Through Narrow Interiors

Village houses (`B01`–`B23`) use `12-stud` grids with `5 × 7.5 stud` R15 doorways and tight stairs:
1. **Agent Parameters:** Always configure `PathfindingService:CreatePath` explicitly:
   - `AgentRadius = 1.6` to `2.0` (tight enough for 5-stud doorways without hugging frames)
   - `AgentHeight = 5.5`
   - `AgentCanJump = false` (prevents immersion-breaking bunny-hopping over furniture)
   - `AgentCanClimb = false`
   - `WaypointSpacing = 4`
2. **Doors & Obstacles:** Attach `PathfindingModifier` (`PassThrough = true`, custom `Label = "Door"`) to openable door leaves so AI paths *through* doorways instead of failing; trigger door opening/banging when AI reaches a `"Door"` waypoint within `5 studs`.
3. **Network Ownership:** Always call `primaryPart:SetNetworkOwner(nil)` on server-driven NPC/entity rigs so clients never hijack monster movement or cause jittery handoffs.
4. **Stuck Detection & Recovery:** Sample entity displacement every `1.0s` while moving. If moved `< 0.6 studs` while not attacking/paused:
   - Recompute path with a slight lateral nudge;
   - After 2 consecutive stuck cycles, fall back to direct waypoint recovery or graceful despawn/reposition out of player LOS (never freeze motionless in front of the player).
5. **Recomputation Throttle:** During chase, recompute paths every `0.35–0.5s` (or when target moves `> 6 studs`), never every `Heartbeat`.

## 3. Clean AI State Machine

Implement every stalker/patrol entity as an explicit state machine (`Patrol -> Investigate -> Chase -> Search -> Retreat/Despawn`) with strict transition rules:
- **Patrol:** Moves between named patrol nodes (`Folder` of anchor parts) at slow walk speed (`6–9 studs/s`), pausing naturally at intersections.
- **Investigate:** Triggered by sound events (sprinting footsteps, slammed door, motorcycle rev, flashlight beam in pitch dark). Moves to last heard position, pauses & scans for `3–5s`.
- **Chase:** Triggered only when **Vision Raycast** succeeds (FOV cone check + distance modified by flashlight/crouch + unobstructed `workspace:Raycast` with `FilterType.Exclude` ignoring transparent foliage/glass). Always fire a **fair telegraph** (`0.4–0.8s` audio sting/pose shift) before sprinting (`14–17 studs/s`, balanced against player sprint + stamina).
- **Search:** On losing LOS for `> 2.5s`, sprints to `lastKnownPosition`, checks 1–2 adjacent rooms/corners, then drops back to `Patrol` or `Retreat`.
- **Anti-Camp / Anti-Softlock:** Entities must never camp indefinitely outside a single-exit hiding spot or story-critical doorway (`maxSearchTime <= 18s`).

## 4. Stealth, Hiding & Clean Indicator Rule

- **Hiding Spots (`CollectionService` tag `HidingSpot`):** Cupboards, under beds, behind curtains/bamboo groves. While hidden, reduce detection radius sharply unless the entity directly witnessed the player entering (`witnessedHide = true`).
- **Hold-Breath / Struggle QTE UI:** Must strictly obey the **Clean Indicator Rule** in [context/ui/DESIGN_SYSTEM.md](../../../context/ui/DESIGN_SYSTEM.md) §0 — box-free `RobotoMono`, dark keycap badges, thin rounded progress/breath track (mimicking `MotorHintsUI` / flashlight `StatusRow`), zero heavy modal boxes.
- **Multiplayer Fairness:** If Player A is caught or chased, ensure Player B can still rescue/revive or lure the entity away without breaking the entity's target lock (`PickNearestValidTarget` re-evaluates cleanly).

## 5. Verification Before Marking Complete
- Test navigation through at least 2 interior doorways and 1 stairwell in live Playtest (`start_stop_play`).
- Verify `SetNetworkOwner(nil)` is active and zero Pathfinding errors appear in `get_console_output`.
- Capture `screen_capture` to confirm silhouette, eye-level framing, and zero wall/doorframe clipping.
