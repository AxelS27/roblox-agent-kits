---
name: roblox-audio-soundscape
description: Author and mix grounded 1996 Indonesian horror soundscapes in Roblox Studio using verified Creator Store foley, build/sfx-catalog.json, SoundGroup bus mixing, indoor/outdoor acoustic transitions, and 3D spatial rolloff. Use whenever adding sound effects, ambient beds, weather audio, UI feedback, or tension stingers.
---

# Roblox 3D Audio & Horror Soundscape Standard

In a 1996 rural Javanese survival horror game, **~50% of immersion and dread comes from sound**. Because an AI agent cannot *hear* raw Roblox asset IDs, discipline around catalog lookup, verified foley, and mix math is mandatory.

## 1. Hard Policy: Verified Foley Only

- **Check [build/sfx-catalog.json](../../../build/sfx-catalog.json) FIRST** before searching the Creator Store. Reuse verified IDs already proven to load cleanly in this place.
- **Real Creator Store Foley Only:** When a new SFX is needed, search verified foley libraries (prefer `ProSoundEffects`, `APMOfficial`, or verified Roblox audio) via `search_asset`.
- **Never synthesize SFX or generate NPC TTS** unless the user explicitly asks for it.
- **Register every newly verified ID** into [build/sfx-catalog.json](../../../build/sfx-catalog.json) immediately with: `soundId`, `category`, `description`, `looped`, `recommendedVolume`, `lengthSec`, and `usedIn`.
- **Verify Loadability in Studio:** After assigning any new `SoundId`, verify `sound.IsLoaded` and `sound.TimeLength > 0` in Studio (`execute_luau` or Playtest) so broken/moderated IDs never ship silently.

## 2. SoundGroup Bus Architecture & Mix Headroom

Route all sounds into structured `SoundService` `SoundGroup` buses so ducking, pause menus, and indoor/outdoor filters work cleanly without clipping:

| SoundGroup | Target Volume Range | Purpose |
| :--- | :--- | :--- |
| `Ambience` | `0.15 – 0.40` | Night crickets, distant forest wind, rain bed, hollow indoor room tone |
| `SFX_World` | `0.35 – 0.75` | Doors, footsteps, light switches, motorcycle, wood/broom foley |
| `SFX_UI` | `0.25 – 0.50` | Inspect paper rustle, objective tick, shutter click, journal page |
| `Horror_Tension` | `0.20 – 0.65` | Sub-bass drone, heartbeat, subtle stingers, chase music |
| `Diegetic_Radio` | `0.15 – 0.45` | 1996 Javanese radio tracks, static tuning sweeps, HT squelch |

**Anti-Clipping Rule:** Never set `Sound.Volume > 1.2` as a hack to overcome bad rolloff — fix `RollOffMinDistance`/`RollOffMaxDistance` or lower competing beds instead. Keep simultaneous ambience beds subtle so quiet details (a wooden creak or distant knock) remain unmistakable.

## 3. 3D Spatialization & Rolloff Budgets

Always attach diegetic world SFX to a `BasePart` or `Attachment` (not `SoundService`) and configure rolloff explicitly:
- **Small interior foley** (clock tick, switch click, bulb buzz, drip): `RollOffMode = Enum.RollOffMode.InverseTapered`, `RollOffMinDistance = 4`, `RollOffMaxDistance = 24–35`.
- **Medium world interactions** (doors, knocks, footsteps, broom, radio): `RollOffMinDistance = 8`, `RollOffMaxDistance = 55–80`.
- **Large outdoor events** (motorcycle engine, distant thunder, generator): `RollOffMinDistance = 15`, `RollOffMaxDistance = 140–250`.
- **Pitch Micro-Variation:** For repeated foley (footsteps, knocks, sweeping, wood drops), vary `PlaybackSpeed = baseSpeed + rng:NextNumber(-0.08, 0.08)` and pick from 2–4 layered variants to eliminate machine-gun repetition.

## 4. Indoor vs Outdoor Acoustic Transitions

*Desa Jagad Liya* constantly transitions between rainy rural roads/forests and enclosed wooden/brick houses (`B01`–`B23`):
- **Smooth Crossfades Only:** Never hard-toggle `Volume` between `0` and `0.5` when crossing a doorway. Tween volume and `EqualizerSoundEffect` (`HighGain` muffled to `-12` to `-18 dB` on outdoor rain/crickets when indoors) over `0.45–0.85s`.
- **Room Tone Swap:** Fade up subtle hollow indoor room tone (`INDOOR_ID`) + mild `ReverbSoundEffect` (`DecayTime = 0.7–1.2`, `WetLevel = -14`) inside closed rooms so interiors feel claustrophobic and hushed.
- **Occlusion Awareness:** When a sound source is behind a closed door/wall, apply a low-pass/high-cut reduction rather than muting completely so players still hear eerie muffled knocks or footsteps.

## 5. Lifecycle & Memory Hygiene
- One-shot dynamic sounds MUST destroy themselves cleanly (`sound.Ended:Once(function() sound:Destroy() end)` + `Debris:AddItem(sound, maxDuration)` fallback).
- Looping client sounds MUST be registered in a `Maid` and cleaned up on character death, map transition, or instance stream-out.
