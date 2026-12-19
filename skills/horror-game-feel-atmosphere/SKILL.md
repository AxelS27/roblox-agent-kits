---
name: horror-game-feel-atmosphere
description: Engine-agnostic game feel, proportional tactile feedback tiers, trauma-squared camera shake, weighty horror kinesthetics, photosensitivity/comfort safety, and translating mood words into lighting/material/atmosphere craft. Use when interactions feel flat or weightless, tuning camera shake/head-bob/hit-feedback, or elevating environmental mood and visual clarity.
---

# Horror Game Feel & Atmospheric Visual Craft

Distilled from `awesome-gamedev-agent-skills` (`game-feel` & `game-visuals`) and calibrated specifically for **grounded, tactile survival horror** (no cartoony arcade bounce or nausea-inducing over-juicing).

## 1. Proportional Feedback Tiers (Horror-Calibrated)

Give every player action a consistent feedback tier so small interactions feel crisp without drowning out true shocks:

| Tier | Camera Trauma | Audio & Visual Bundle | Example Horror Events |
| :--- | :--- | :--- | :--- |
| **Micro** | `0.00` | Crisp foley tick + subtle pose shift / micro dust | Footstep, light switch click, UI focus, picking up note |
| **Small** | `0.08 – 0.15` | Foley + subtle ease-out settle + local glint/particle (`2–6`) | Door latch/rattle, drawer slide, broom sweep, camera shutter click |
| **Medium** | `0.25 – 0.45` | Layered impact foley + brief FOV breath (`±2–3°`) + light flicker | Heavy door slam, thunderclap nearby, bandage finish, kick-start engine |
| **Large** | `0.65 – 0.90` | Sub-bass boom + trauma² shake + vignette pulse + brief motion beat | Entity grab/strike, near-miss scare, player hit/downed, lightning strike |

**Golden Rules:**
- **Anti-Flashy & Unhurried ("Santai, Jangan Flashy"):** *Desa Jagad Liya* (1996) is slow, grounded psychological horror. Never add flashy screen pulses, rapid 180° camera whips, loud arcade stingers, or dramatic blur pops on ordinary exploration/border/UI interactions — understated, quiet, human pacing always feels more real and more unsettling.
- **Hook Real State Transitions:** Trigger feedback from confirmed state changes (latch engaged, shutter fired, damage landed), never sloppy polling.
- **Ease Everything That Moves:** Use `EaseOut` for natural physical settling (doors, drawers, camera pan), `EaseIn` only for deliberate anticipation (wind-up, slow breath). Never use linear tweens for mechanical or organic motion.
- **Keep Juice Off Colliders:** Apply shakes, sway, and visual recoil ONLY to camera offsets or visual-only pivots — never shake physics/collision bodies.

## 2. Trauma-Squared Camera Shake (Zero Nausea, Zero Drift)

Random `math.random()` offsets every frame buzz like broken static. Always drive shake with **smooth decaying trauma²**:
- Maintain `trauma` clamped in `[0, 1]`; events call `addTrauma(amount)`.
- Decay linearly in **real time** (`trauma = math.max(0, trauma - decay * dt)` where `dt = math.min(dt, 0.1)`).
- Compute intensity quadratically: `shake = trauma * trauma * userStrength` (high peaks feel visceral, tail settles gently to exact rest).
- Sample smooth noise or non-harmonic summed sines (`math.sin(t * 1.7)`, `math.sin(t * 2.3)`, `math.sin(t * 1.1)`) for offset + subtle roll.
- **Exact Rest Guarantee:** When `trauma == 0` (or on cutscene/death/cleanup), snap offsets cleanly back to `CFrame.identity` — never let camera roll/pitch drift permanently.

## 3. Translating Mood Into Concrete Visual Atmosphere

When a brief asks for a feeling ("make it feel rainy, humid, eerie, cinematic, non-plastic"), map directly to concrete scene levers:
- **"Looks plastic"** -> Increase architectural roughness (`0.85–0.96`), zero `Metalness` on matte wood/plaster/soil, lower `EnvironmentSpecularScale`, break uniformity with grime/moisture roughness variation.
- **"Make it feel rainy & humid"** -> Cool slate-blue fog depth + darker wet ground/road roughness (`0.25–0.40` puddles/asphalt) catching warm amber porch lamp streaks + rain streaks + ground splash ripples + muffled indoor rain audio transition.
- **"Make it cinematic & eerie"** -> Quiet the background first! Confine the brightest warm lights (`#FFB85C`) to 1–2 focal storytelling spots per view so silhouettes, doorway frames, and fog depth layers read immediately.
- **"Floor/textures shimmer when moving"** -> Check high-frequency normal maps, subpixel edges, and glossy specular aliasing during a slow camera pan.
- **Compare Before/After Fairly:** Always evaluate visual upgrades at the exact same camera angle, time-of-day preset, and real play lighting (including lowest target graphics tier).

## 4. Comfort, Photosensitivity & Accessibility Guardrails

- **Photosensitivity Cap (WCAG 2.3.1):** Never flash bright full-screen lights or lightning strobes faster than **3 flashes per second**; keep flashlight/camera flash pulses clean and controlled (`<= 0.16s` single burst with cooldown).
- **Avoid Routine Motion Sickness:** Keep walk head-bob subtle and sinusoidal; never add aggressive FOV warping or heavy camera roll during normal walking.
- **Muted-Audio & Reduced-Motion Readability:** Critical gameplay events (locked door, stamina low, damage taken, photo captured, entity threat) MUST still read clearly visually even if audio is muted or screen shake is toned down.
