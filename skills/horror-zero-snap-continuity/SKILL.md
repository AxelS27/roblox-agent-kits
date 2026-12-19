---
name: horror-zero-snap-continuity
description: Strict Zero-Snap Continuity Standard for Desa Jagad Liya (1996) and AAA survival horror games. Bans abrupt 1-frame teleports, camera pops, instant character orientation snaps, harsh volume/fog jumps, and snappy arcade tweens across borders, seating, doors, 3D inspection, dialogue entry, weather, and camera shake. Use whenever implementing or reviewing any player transition, camera movement, world boundary, seat, door, inspect overlay, lighting/fog change, or cutscene handoff.
---

# Zero-Snap Continuity Standard (Anti-Abrupt Transition Law)

Nothing breaks horror immersion faster than a 1-frame snap — a teleporting camera, an instant 180° body flip, a sudden wall of fog, or a weightless UI pop. Every state change in *Desa Jagad Liya* (1996) MUST have **anticipation, physical weight, and continuous spatial motion**.

---

## 1. The Core Law: Never Snap What Can Glide

Before shipping ANY transition, verify that NONE of the following abrupt patterns exist:

| System | FORBIDDEN (Abrupt / Gamey) | REQUIRED (Smooth AAA Horror Standard) |
| :--- | :--- | :--- |
| **Outer World Borders** | Instant `hrp.CFrame = returnCF` teleport when touching map edge; fog popping from `0` to `0.8` at the boundary line; fast flashy 180° camera whip (`< 1.0s` or linear `LookVector:Lerp`) or sudden screen flash | **3-Stage Calm Phasing:** (1) Distance-phased fog + subtle wind starting `50–65 studs` early; (2) Gradual brush/mud slowdown (`BorderSlowFactor` `1.0 -> 0.58`) in final `24 studs`; (3) **Unhurried Physical Auto-Walk Turn-Back** (`1.2–1.5s` quintic **spherical yaw angle** turn — never `LookVector:Lerp` which whips at 180°! — zero screen flash/pulse, relaxed `~0.64×` walkback pace on foot for `~2.0s`). Reserve silent hard-clamp ONLY as an emergency safety net `+24 studs` behind. |
| **Supernatural Barriers** *(e.g. L03 Looping Fog / River Current)* | Instant dry teleport on frame 1 before any visual/audio buildup | Build up via creeping *Pedut* fog or `0.45–0.55s` physical current push + trauma² shudder + SFX wash; execute any hidden reposition ONLY at peak obscuration/wash so zero frame-pop is visible. |
| **Seating & Stand-Up** | Instant `hum.Sit = false` + `hrp.CFrame = standPos` causing a 1-frame eye-height jump | Capture pre-transition eye Y and smoothly glide vertical camera offset over `0.40–0.50s` (`Sine.Out`, while still allowing free mouse look) + subtle wood/cloth foley. |
| **Doors & Physical Props** | Fast arcade swing (`<= 0.55s`) or instant hinge flip | Weighty 1996 timber easing: `0.95–1.15s` open, `0.75–0.85s` close (`Quad`/`Sine Out`) with synced creak/latch SFX. |
| **3D Item Inspection** | Instant pop-up UI (`<= 0.18s` blur/fade) with static object already frozen mid-screen | Smooth `0.32–0.38s` `Sine.Out` blur/UI fade + **tactile lift-in** (3D object glides smoothly upward & closer to viewing center like Raka raising it to his eyes). |
| **Dialogue & Cutscene Entry** | Instant 1-frame `hrp.CFrame = CFrame.lookAt(pos, npc)` body snap; text firing immediately | Smoothly lerp character facing (`~0.30–0.35s` `Sine.InOut`) alongside letterbox entry (`~0.42s`), then hold a natural quiet beat before the first line. Use `HoldCutsceneCamera = true` across chained cutscenes so camera never flashes back to First-Person between shots. |
| **Camera Shake & Recoil** | Writing `cam.CFrame *= CFrame.Angles(rng, rng, 0)` directly (causes jitter + permanent aim drift) | **Zero-Drift Trauma²:** Remove applied offset at `RenderPriority.Camera - 2`, apply smooth summed-sine `trauma * trauma` offset at `Camera + 3`, snap cleanly to `CFrame.identity` at rest. |
| **Atmosphere, Fog & Audio** | Multiple scripts fighting `Atmosphere.Density`, or hard-toggling `Sound.Volume` `0 <-> 0.5` | Single authoritative writer (e.g., `HorrorLightingController` reading additive `Lighting` attributes like `BorderFogBoost`), exponential smoothing `1 - math.exp(-rate * dt)`, and `0.45–1.0s` audio crossfades. |

---

## 2. Anti-Flashy, Unhurried Groundedness Law ("Santai & Berbobot")

*Desa Jagad Liya* (1996) is **slow, understated, grounded psychological horror** — NEVER arcade, dramatic-flashy, or over-animated:
- **Zero Gratuitous Flashes or Screen Pulses:** Do NOT add sudden screen overlays, fog spikes, bright flashes, or loud stingers on routine exploration events (like reaching a forest border, sitting down, picking up a note, or opening a normal door). Let continuous atmosphere do the work quietly.
- **Never Whip the Camera (Spherical Yaw Rule):** Never use `startLook:Lerp(targetLook, alpha)` for turns near 180° — linear vector lerp collapses toward zero at the midpoint and **whips the camera violently**! Always interpolate spherical yaw (`atan2` shortest signed angle) with **quintic smootherstep** (`t^3 * (t * (6t - 15) + 10)`) at calm human head-turn speed (`~1.2–1.5s` for 180°).
- **Calm, Relaxed Pacing:** Keep auto-walk/guided movements at a relaxed walk (`~0.60–0.70×` normal speed) rather than briskly bolting; give every turn and stop a subtle human breath.
- **Frame-Rate Independence:** Never write `x = x + (target - x) * 0.1` (breaks across 30/60/144 Hz). Always use `1 - math.exp(-speed * math.min(dt, 0.1))`.
- **Natural Easing:** Use quintic smootherstep or `Sine.InOut` for camera/body turns, `Sine.Out` / `Quint.Out` for settling, and NEVER `Linear` for human or wooden motion.
- **No Unresponsive Sluggishness:** Keep interactive UI/seat/inspect transitions calm yet responsive (`0.32–0.46s`, allowing free mouse look during seat glide and clean closing without stuck locks).

## 3. Pre-Ship Zero-Snap Audit
Before marking any gameplay/UI/camera task complete, check:
1. Does the camera ever jump >0.5 studs in a single frame outside an intentional cinematic hard cut?
2. Does the character's facing or position ever teleport visibly without peak fog/fade cover?
3. Does any fog, lighting, blur, or audio layer pop abruptly instead of phasing smoothly?
4. When a transition finishes (or is interrupted by death/respawn/disconnect), are ALL locks, `BindToRenderStep` bindings, and attributes restored cleanly?
