---
name: roblox-cinematic-cutscene
description: Slow-paced, Steam-quality cinematic cutscene and NPC conversation standard for Desa Jagad Liya (1996) in Roblox Studio. Use whenever designing, scripting, or polishing any NPC dialogue, scripted wake-up, doorway reveal, escort handoff, aerial drone shot, horror reveal, or story cutscene so every conversation locks player input/interactions cleanly, uses unhurried cinematic pacing, natural 1996 Indonesian speech, and multi-angle framing.
---

# Roblox Cinematic Cutscene & Dialogue Standard (Slow-Paced)

Every story conversation and scripted dramatic beat in *Desa Jagad Liya* (1996) is treated as a **deliberate, unhurried cinematic scene** — never a rushed exposition dump and never a loose chat where the player can wander away or trigger stray prompts.

---

## 1. Core Mandate: Every Conversation = Full Cutscene

1. **Mandatory Cutscene Lock on All NPC Conversations:**
   - Every NPC dialogue sequence (`mode == "Speech"`) **must** set `cutscene = true` and `lockPlayer = true` in `ReplicatedStorage.Shared.DialogueData` (and pass `targetNpc = npcModel` when triggered from server services, or rely on `DialogueController`'s automatic nearest-speaker NPC resolution).
   - While a cutscene or conversation is active, the player **must not** be able to move, jump, crouch, open Tab menu, use tools, or trigger any world `ProximityPrompt`:
     - `Character:SetAttribute("IsInCutscene", true)`
     - `Character:SetAttribute("IsInDialogue", true)` (during dialogue)
     - `Player:SetAttribute("PrologueCutsceneActive", true)` (during multi-stage scripted cutscenes)
     - `ProximityPromptService.Enabled = false`
     - `PlayerModule:GetControls():Disable()` + `ContextActionService` high-priority movement/jump sink + `Humanoid.WalkSpeed = 0` / `JumpPower = 0` / `AutoRotate = false`
   - Only brief 1–2 line inner **`Thought`** or **`Radio`** callouts during active exploration/stealth may leave player controls unlocked.

2. **Clean Restoration (Zero Broken First-Person Body):**
   - Never blindly set `part.LocalTransparencyModifier = 0` on all character parts when ending a cutscene — `CustomFirstPerson` manages head/accessory/arm visibility. Always snapshot each part's prior `LocalTransparencyModifier` before hiding and restore cleanly on exit (or leave character parts untouched when `DialogueController`'s OTS/TwoShot camera intentionally shows Raka!).
   - Always call `DialogueService.StopForAll(true)` before transitioning into a non-dialogue cinematic (such as an aerial drone sweep or black-screen transition) so two subtitle overlays never stack.

---

## 2. Slow-Paced Rhythm, Deterministic Timing & Zero Cut-Off ("Nothing to Rush")

Horror and human drama require **silence, stillness, and breathing room**. Never race through beats, and **never let a cutscene interrupt an unfinished subtitle or inspection**.

| Element | Slow-Paced Timing Standard | Avoid |
| :--- | :--- | :--- |
| **Event-driven post-subtitle wait** | Wait deterministically until `DialogueClient.IsPlaying() == false` (and `IsInspecting == false`) **PLUS `1.1s – 1.6s` quiet breath** before triggering the next cutscene beat (e.g., an NPC knocking on a door) | Blind `task.delay(4.0)` timers that cut off an active subtitle mid-sentence |
| **Pre-speech silence** (after fade-in or door opening) | `0.8s – 1.4s` quiet pause to read body language & room | Instant text popping on frame 1 |
| **Text reveal: Cutscene vs Dialogue** | **Cutscene / Drone / Narration text:** Smooth Fade-In (`~0.55–0.65s Sine Out`) -> hold -> Fade-Out (`~0.55–0.75s Sine InOut`) with `MaxVisibleGraphemes = -1` (like Prologue Drone Shot). **Dialogue (`Speech` / `Radio`):** Typewriter effect (`MaxVisibleGraphemes` synced to TTS or `0.032–0.038 s/char`) | Running typewriter ticks on cutscene narration/monologues, or snapping drone subtitles without fade-in/out |
| **Line hold duration** (`duration`) | `3.8s – 5.8s` (match natural spoken cadence) | Cutting lines before player finishes reading |
| **Breath pause between lines** (`pauseAfter`) | `0.65s – 0.95s` (longer `0.9–1.2s` after an emotional/ominous turn) | Back-to-back rushed text walls |
| **Door swing / physical reveal** | `1.0s – 1.35s` smooth `Quad`/`Sine` Out with verified `ProSoundEffects` SFX | Snappy `0.4s` pop-open |
| **Wake-up / stand-up motion** | `2.8s – 3.5s` groggy double-blink fade + slow head lift + interactive stand-up | Instant standing teleport |
| **Aerial / drone shot transitions** | `6.5s – 8.0s` per shot, **CLEAN HARD CUTS between shots (NO fade-in / fade-out between shots!)** | Fading to black between every drone shot |

---

## 3. Natural 1996 Indonesian Dialogue Craft

> **Writing Companion Skill (Mandatory):** Always pair this section with `horror-dialogue-conversation-craft` for Epistemic Knowledge Gates (anti-omniscience), causal callback/handoff threading, 4-stage micro-arcs, character voice fingerprints, subtext, and anti-AI-slop auditing.

- **Write how real Central Javanese people spoke in 1996** — warm, grounded, slightly informal in casual moments (`"Eh... udah bangun toh, Mas?"`, `"Pelan-pelan aja, jangan buru-buru gerak dulu."`, `"Lho... ini di mana?"`), respectful yet guarded when touching village taboos.
- **No exposition dumps:** Break information into a **real back-and-forth conversation** where Raka interrupts, asks follow-ups, or reacts with disbelief (`"Pingsan...?"`, `"Tunggu, Mas..."`).
- **Two-Line Subtitle Budget:** Keep every single line crisp enough to fit comfortably within **1–2 lines** in `DialogueUI`'s widened bar (`MaxSize = 1280×200`, `RobotoMono`). If a thought needs more room, split it into two beats with a natural `pauseAfter` pause and a fresh camera angle or subtle expression change.
- **Punctuation Rule (ZERO Em-Dashes `—`):** **Never** use em-dashes (`—`) anywhere in dialogue subtitles or cutscene narration! Prefer natural commas (`,`), periods (`.`), or ellipses (`...`). Only use a plain hyphen (`-`) sparingly when truly needed, and never overuse dashes across lines.
- **Pair every line with acting metadata:** Always author `emotion` (`Warm`, `Serious`, `Worried`, `Suspicious`, `Sad`, `Scared`), `gesture` (`Wave`, `Explain`, `Warn`, `Point`, `Nod`), and optional `cameraShot` (`OTS_NPC`, `OTS_Player`, `CloseUp_NPC`, `TwoShot`, `SideProfile_NPC`, `LowAngle_NPC`) so `NpcExpressionController` and `DialogueController` bring the scene alive.

---

## 4. Camera Choreography, Asset Pre-Streaming & Spatial Continuity

1. **Pre-Load & Pre-Stream ALL Cutscene Props/Assets First (`StreamingEnabled` Safety):**
   - Before opening a cutscene or jumping camera positions across the map (especially multi-shot aerial drone sweeps), the server **must** pre-stream EVERY shot's region with `player:RequestStreamAroundAsync(shotPos, 5.0)` while the screen is still dark (and preload key meshes/textures via `ContentProvider:PreloadAsync` when appropriate), plus allow a brief settle beat (`0.4s–0.6s`) so **zero buildings, foliage, or props pop in mid-shot**.
2. **Spatial Continuity (No Magic Off-Screen Teleports!):**
   - Never magically teleport the player and NPC to a brand-new location after an establishing/drone narration shot (e.g., if Raka and Kang Darma were talking at the bedroom doorway before a village overview montage, they **must still be at the bedroom doorway** when the montage ends — only moving outside when they physically walk out together!).
3. **Clean Hard Cuts Between Drone Shots:**
   - Multi-shot aerial/establishing cutscenes must switch between shots with **clean hard cuts (no fade-in / fade-out between shots)** so the sequence flows seamlessly without repetitive black flashes.
4. **Multi-Angle Cutscene Coverage (`DialogueController`):**
   - Opening beat: **`OTS_NPC`** or **`TwoShot`** establishing both speakers and their surroundings.
   - Raka responding: **`OTS_Player`** (hard cut on speaker change).
   - Emotional / secretive / ominous beat: **`CloseUp_NPC`** (tighter `FOV ~44`, slower drift).
   - Every 3rd beat: **`TwoShot`** or **`SideProfile_NPC`** to ground spatial geography.
   - Always keep `getSafeCutscenePos` wall-raycast clearance active so indoor walls, doorframes, or wardrobes never block the lens!
5. **Doorway & Interior Reveals + Light Switch State Sync:**
   - Place the NPC cleanly outside the door's swing arc (never intersecting the door leaf).
   - Stage lighting before the reveal (warm amber tungsten `Color3.fromRGB(255, 192, 112)` inside houses so faces and eyes read clearly).
   - **NEVER toggle `PointLight.Enabled` directly in a cutscene script while leaving its wall switch out of sync!** Every interior lamp wired to an `InteractiveLightSwitch` (`Sw_*` with `TargetLamp`) must be turned on/off by setting `switchPart:SetAttribute("IsOn", enabled)` (with `LightSwitchService` reacting via `GetAttributeChangedSignal("IsOn")`) so `SwitchRocker` tilt (`-14°` ON / `+14°` OFF), `BulbGlow` Neon material, `SwitchPrompt.ActionText` (`"Matikan"` / `"Nyalakan"`), and `PointLight` always stay 100% synchronized. If a player can toggle a switch during/after a cutscene, the switch must never require two presses or show the inverted prompt.
6. **Letterbox & Clean UI:**
   - NPC dialogue cutscenes use `DialogueController`'s `11%` movie letterbox bars + subtitles centered cleanly inside the bottom bar (`CUTSCENE_SUB_POS`).
   - Custom aerial/title cutscenes use box-free `RobotoMono` subtitles + `[SPACE] LEWATI CUTSCENE` matching `context/ui/DESIGN_SYSTEM.md`.

---

## 5. Scene & Character Mood Direction (Lighting, Camera & Acting Alignment)

Every cutscene must feel emotionally tailored to the **exact mood of the scene and the character's inner state** — never one-size-fits-all:

| Scene / Character Mood | Lighting & Atmosphere | Camera & Pacing | Acting & Expressions |
| :--- | :--- | :--- | :--- |
| **Warm Relief / Grounded Human** *(e.g. Kang Darma, Bu Sari sore)* | Warm amber tungsten (`#FFB85C`), soft afternoon sunbeams, gentle light haze | Eye-level `OTS_NPC` / `TwoShot` (`FOV 50–56`), soft unhurried drift | `Warm` expression, relaxed `Wave`/`Explain` gestures, friendly pauses |
| **Grief / Vulnerability** *(e.g. Bu Lastri, Ratna memory)* | Muted interior shadows, softer fill light, cool window light | Closer `CloseUp_NPC` (`FOV 44–46`), slower stillness, longer `pauseAfter` (`0.8–1.1s`) | `Sad`/`Worried` expression, downward/hesitant gaze, quiet breath beats |
| **Guarded / Village Taboo** *(e.g. Pak Lurah, Mbah Wiro, Pak Slamet)* | High-contrast side lighting, heavier evening shadows | `SideProfile_NPC` / subtle `LowAngle_NPC` (`FOV 46–48`), deliberate stillness | `Serious`/`Suspicious` expression, `Warn` gesture, elderly auto-hunch for Mbah |
| **Dread / Supernatural Reveal** *(e.g. Pak Warsito storm, Penari Merah, Jagad Liya)* | Flickering bulbs, sudden blackout, lightning strobe, thick cold fog | Tight unstable drift or dead-still lock before a sharp reveal | Silent stare, sudden cut to black or sound drop before the scare hit |

---

## 6. Ambience, Foley SFX & Steam-Quality VFX Layering

A Steam-grade cutscene feels alive even when nobody is speaking. Never leave a scene in flat, sterile silence unless using an intentional **horror sound-drop** right before a scare:

- **Layered Cutscene Ambience:** Maintain subtle, location-appropriate background audio throughout every cutscene (e.g., soft post-rain afternoon birds/cicadas & gentle wall-clock ticking inside a village house; low distant rain on tin roofs; muffled wind or faint pelog gamelan near northern forest edges). Duck ambience smoothly by ~25% when dialogue plays, and only cut ambience abruptly for deliberate horror tension.
- **Synced Physical Foley SFX:** Every physical motion on screen must have grounded, verified Creator Store audio (`ProSoundEffects`, strictly zero synthetic AI SFX or unrequested TTS):
  - Bed/cloth rustle on wake-up, wood knocks (`rbxassetid://9120918417`), lock click/rattle (`rbxassetid://242135745`), slow wood door creak (`rbxassetid://9120839010` open / `rbxassetid://9120839870` close), footsteps on tile/wood, glass/cup clinks, thunderclaps.
- **Subtle Atmospheric VFX:** Reinforce realism with restrained, non-distracting visual details — rising steam wisps from hot tea, drifting warm dust motes in afternoon sunbeams, subtle camera breathing/vignette, lamp filament flicker, wood-dust bursts on heavy door bangs, or rain streaks on windows. Keep particles understated and matte-realistic per `docs/art-style-spec.md`.

---

## 7. Simple Interactive Cutscene Beats & Light QTEs

Longer cutscenes stay engaging when the player occasionally participates through **simple, tactile micro-interactions** without breaking cinematic flow:

- **Grounded Micro-Interactions:** Use light, intuitive prompts at natural story moments — e.g., `[SPACE]` / `[F]` to *Sit Up / Stand Off Bed*, *Open / Accept Key or HT*, *Steady a Jammed Door*, or a brief rhythmic QTE during tense reveals/chases.
- **Clean Indicator Rule (Mandatory):** Every interactive cutscene prompt or QTE **must** follow the box-free `RobotoMono` dark-keycap + thin rounded track style of `MotorHintsUI` and `EquippedItemHintsUI.StatusRow` (`context/ui/DESIGN_SYSTEM.md` §0). Never add bulky boxed popups or bright arcade buttons over a cinematic frame.
- **Forgiving Timing in Narrative Beats:** Story-beat interactions should feel tactile and responsive (never punishing the player with cheap fails during quiet character scenes); reserve high-stakes HP/Lives QTE penalties for genuine horror threats and chases.

---

## 8. Strict First-Person Head/Accessory Hiding & Smooth Drone Camera Rules

- **Zero First-Person Head / Accessory Clipping (Mandatory):**
  - Never spawn opaque local shadow-proxy clones of `Head` or `Accessory` handles near the First-Person camera — UGC hair/hat meshes extend well beyond `Handle.Size` and will clip directly into the player's view (showing the hollow inside of the head/hair).
  - Always hide `Head` and **all** descendants of `Accessory` and `Hat` (`LocalTransparencyModifier = 1`, including late-streamed accessories via `DescendantAdded`) whenever in First-Person gameplay OR during any First-Person scripted cutscene (`IsFirstPersonCutscene = true`).
  - Enforce a geometric safety guard in `CustomFirstPerson`: whenever `(camera.CFrame.Position - head.Position).Magnitude < 1.65`, **force** `showLocalHead = false` so no cutscene or camera handoff can ever reveal the inside of the player's head or accessories.
- **Grounded Wake-Up Exploration & Clear Time Continuity:**
  - After any wake-up cutscene, always return movement/control to the player first so they can explore the room freely before an NPC arrives; keep incoming NPCs unspawned/hidden until their knock/entry beat actually starts.
  - **Zero-Flash Wake-Up & Stand-Up:** Never use rapid double-blinks or dark flash dips when waking up or standing off a bed. Use a single calm fade-in (`0 → 1` over `~2.0s`) on wake-up, and when standing up glide the camera smoothly (`~0.72s` `Sine.InOut`) directly from seated eye height to standing eye height with zero black screen flash.
  - Never write omniscient wake-up lines (e.g., magically knowing whose room it is or how long they slept before inspecting clues), and always make multi-hour / overnight time skips explicit in both room clues (e.g. wall clock) and NPC explanation.
- **Mandatory 11% Movie Letterbox Bars & In-Bar Subtitle Placement on ALL Cutscenes & Drone Shots:** Every cutscene — including First-Person wake-ups, doorway reveals, NPC conversations, AND aerial/drone montages — **must** display `11%` top and bottom black letterbox bars (`BAR_H = 0.11`, `BackgroundColor3 = Color3.fromRGB(0, 0, 0)`). Whenever letterbox bars are visible (`CutsceneLetterboxActive = true` or `cutsceneActive = true`), **ALL subtitles and cutscene prompts** (including `Thought` monologues like wake-up thoughts) **must be placed inside the bottom black letterbox bar** (`AnchorPoint = Vector2.new(0.5, 0.5)`, `Position = UDim2.fromScale(0.5, 0.945)`, `Scrim.BackgroundTransparency = 1`) — **never** floating above the black bar!
- **Pre-Streamed Hard-Cut Aerial / Drone Cutscenes & Spatial Continuity:**
  - Always pre-stream **all** aerial target regions in parallel via `player:RequestStreamAroundAsync(pos, 5.0)` **before** Shot 1 begins (and warm them up during the preceding dialogue if possible) so every building, tree, roof, and prop is already rendered with zero pop-in.
  - Use **clean hard cuts** between aerial shots (and when cutting back to the characters) — **never** insert fade-in / fade-out black dips between drone shots. Drive each shot's camera glide with quintic smoothstep easing plus frame-rate-independent exponential `CFrame:Lerp` gimbal damping.
  - Keep `IsInCutscene = true` continuously asserted throughout the drone montage so `HotbarUI`, `EquippedItemHintsUI`, and `MovementHintsUI` never flash on screen.
  - **Spatial Continuity:** After an aerial/illustrative montage ends, cut back to the **exact same location** where the characters were standing (e.g., bedroom doorway) — never magically teleport them outside onto a porch or yard.
  - **Zero First-Person Flash Between Chained Cutscenes (`HoldCutsceneCamera`):** When one cutscene/dialogue chains directly into another (e.g., `Act1_KangDarma_Intro` → Village Drone → `Act1_KangDarma_AfterDrone`), set `localPlayer:SetAttribute("HoldCutsceneCamera", true)` before the first segment ends so `DialogueController.stopNpcCutscene()` holds the `Scriptable` camera, controls lock, and `IsInCutscene = true` without lerping back into the player's head. Clear `HoldCutsceneCamera = false` only once the **final** cutscene segment in the chain has taken over so First-Person is restored exactly once at the very end.

---

## 9. Unified Subtitle Spec (Prologue / `DialogueUI` Standard), Queueing & Canon Consistency

Every cutscene, narration bar, and drone montage **must** match the Prologue `DialogueUI` typography, palette, and queueing contract 1:1 so the entire game feels visually cohesive:

- **Typography & Layout (1:1 with `DialogueController`):**
  - Font: `Enum.Font.RobotoMono` everywhere.
  - Container: box-free, width `0.92`, `MaxSize = Vector2.new(1280, 200)`, soft horizontal gradient `Scrim` (`Color3.fromRGB(6, 7, 9)`, transparency keypoints `0.0→1.0`, `0.14→0.25`, `0.5→0.0`, `0.86→0.25`, `1.0→1.0`).
  - Speaker Name (`Speech` / Drone Narration): `TextSize = 13`, monochrome silver-white `Color3.fromRGB(206, 209, 214)`, `TextStrokeTransparency = 0.55`, centered, with a **`42×1px` thin `AccentRule`** directly beneath (`Color3.fromRGB(164, 168, 174)`, `BackgroundTransparency = 0.35`).
  - Body Text: `TextSize = 18` (`Speech` / `Radio` / `Narration`) or `17` (`Thought` / `Whisper`), `LineHeight = 1.24`, `TextWrapped = true`, centered, **2-line max**:
    - `Speech` / `Narration`: `BONE_SPEECH = Color3.fromRGB(234, 232, 224)`
    - `Thought`: `BONE_THOUGHT = Color3.fromRGB(214, 212, 202)` (italic, no nameplate)
    - `Radio`: `RADIO_TEXT = Color3.fromRGB(204, 218, 196)` / `RADIO_ACCENT = Color3.fromRGB(168, 196, 156)`
    - `Whisper`: `WHISPER_TEXT = Color3.fromRGB(184, 198, 196)` (italic, no nameplate)
  - Cutscene Letterbox: `11%` top & bottom black bars (`BAR_H = 0.11`), subtitle anchored at `UDim2.fromScale(0.5, 0.945)`.
  - **Zero Em-Dashes (`—`):** Never use `—` in player-facing subtitles; use natural commas, periods, ellipses `...`, or plain hyphen `-` sparingly.
- **Cutscene Fade-In / Fade-Out vs Dialogue Typewriter (Mandatory Split):**
  - **Cutscene Text = Fade-In / Fade-Out:** All cutscene narration, aerial/drone subtitles (`PrologueCutsceneController`, `Act1IntroController`), and cutscene wake-up/driving monologues (`mode == "Narration"` or non-dialogue lines inside an active cutscene, or `textEffect = "Fade"`) **must** set `MaxVisibleGraphemes = -1` and reveal via smooth **Fade-In (`0.55–0.65s Sine Out`)** -> hold cleanly through voice/duration -> smooth **Fade-Out (`0.55–0.75s Sine InOut`)**, with zero typewriter clicking SFX.
  - **Dialogue Text = Typewriter:** Character conversations (`mode == "Speech"`, `mode == "Radio"`) and interactive gameplay responses use the **Typewriter** effect (`MaxVisibleGraphemes` synced to TTS cadence or `DEFAULT_TYPE_SPEED`).
- **Strict Subtitle Queueing & Post-Queue Breathing Beat:**
  - Sequential inspection thoughts (`Act1_Inspect_*`, clue thoughts) must use `interrupt = false` and equal priority so rapid inspections **queue in order** and never cut off an earlier subtitle.
  - `DialogueClient.IsPlaying()` must remain `true` while `activePayload ~= nil or #queue > 0` (setting `activePayload` synchronously before `task.spawn` so there is zero 1-frame gap).
  - Any triggered follow-up beat (like an NPC knocking on the door after `4/4` inspections) must wait deterministically until **all queued subtitles finish**, then hold a calm **`2.0–2.5s` quiet breathing pause** before firing.
- **1-by-1 Inspection Lock & Environmental Peer Zoom:**
  - Sequential clue inspections **must be strictly 1-by-1**: once an inspection triggers its thought subtitle, lock/disable all other inspect prompts (and guard `InspectController.openInspect` with `DialogueClient.IsPlaying()`) until the current subtitle finishes completely + `~0.25s` settle beat.
  - Non-3D environmental inspects (such as looking out a window, reading a wall notice, or peering through a gap) must perform a smooth, subtle camera zoom-in (`~0.75s` `Sine.InOut`, FOV `70 → 46`) toward the subject with gentle breathing sway while the thought plays, then smoothly glide back (`~0.60s`, FOV `46 → 70`) to First-Person.
- **Universal Front-Facing & Balanced-Scale 3D Viewports (InspectUI, Hotbar & Backpack — ALL Items/Objects):**
  - Every 3D `ViewportFrame` in the game (`InspectController`, `HotbarController`, `TabMenuController` grid thumbnails & detail preview) **must** normalize every item/object identically:
    1. **Balanced Scale:** Compute bounding-sphere radius `rawRadius = bboxSize.Magnitude * 0.5` and normalize with `clone:ScaleTo(clone:GetScale() * (0.65 / rawRadius))` (`TARGET_RADIUS = 0.65`) so tiny items (keys, bottles) and large props (clocks, frames, axes, brooms) appear visually balanced 1-to-1 relative to each other.
    2. **Front-Facing Alignment:** Strip world rotation (`invRot`), rotate `180°` around Y so local front (`-Z`) faces directly toward the viewport camera at `(0, 0, +dist)`, center bounding box at `(0, 0, 0)`, and default to clean front-facing angle (`InspectYawDeg = -14°`, `InspectPitchDeg = 8°`, or `0°` when explicitly set on flat objects like clocks/portraits).
    3. **Trig Camera Framing:** Compute `baseDist = TARGET_RADIUS / math.sin(math.rad(fov * 0.5))` and place camera at `baseDist * 1.15` for Hotbar/Backpack slot thumbnails and `baseDist * 1.32` (zoom `0.72×..2.15×`) for large 3D Inspect.
- **Character Knowledge & Authentic Javanese Naming:**
  - Never let Raka speak names or facts he has not yet discovered (e.g., before meeting Bu Lastri in Act 1C, Raka only knows *"anak kecil yang hilang"*, never the name `"Laras"`).
  - Keep regional Central Java naming 100% consistent across all scripts, prompts, objectives, and UI: **`Mas Darma`** (never `"Kang Darma"`), everyday Indonesian prop labels (**`Kasur`**, never `"Dipan"`).

---

## 10. Mandatory Visual & Audio Verification Gate

Before declaring any cutscene or conversation complete, run a live Studio Playtest and verify:
1. **Console Audio Audit (`get_console_output`):** Zero `"Failed to load sound"` or asset-type mismatch errors.
2. **Visual Screenshots (`screen_capture` + `read_file`):** Inspect at least:
   - Opening pose/framing (e.g., seated on bed, doorway opening)
   - Active NPC dialogue cutscene shot (11% letterbox, clean framing, expression matching mood, zero wall/limb clipping, zero world prompts visible)
   - Post-cutscene handoff back to First-Person (clean HUD restoration, zero stray local body parts, correct next objective).
