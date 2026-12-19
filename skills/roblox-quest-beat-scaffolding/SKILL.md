---
name: roblox-quest-beat-scaffolding
description: End-to-end blueprint and consistency checklist for authoring new Main Story beats, mandatory village tasks (SQ-02..SQ-06), 35mm photo documentation quests (DOC-01..DOC-05), NPC dialogue trees, and F8 Chapter Select jumps in Desa Jagad Liya (1996). Use whenever implementing a new Act, chapter beat, quest objective, or narrative trigger.
---

# Quest Beat & Narrative Scaffolding — Desa Jagad Liya (1996)

Every narrative beat in *Desa Jagad Liya* touches up to **6 synchronized touchpoints**. Skipping even one causes silent quest softlocks, missing Journal updates, or broken playtest shortcuts.

## 1. Non-Negotiable Canon Rules

1. **Verify [docs/story-master.md](../../../docs/story-master.md) & [docs/exploration-design.md](../../../docs/exploration-design.md) FIRST** for exact beat order, character names (e.g., Raka, Mas Darma, Mbah Ningsih, Pak Warsito, Bu Lastri, Pak Slamet), time-of-day lighting preset, and weather state.
2. **Zero Optional Side Quests:** Both `SQ-01..SQ-06` and `DOC-01..DOC-05` are **mandatory Main Quest steps**. Never gate or label them as optional.
3. **Session-Scoped Only:** Never add DataStore persistence; store progression in server service state + mirrored `Player` attributes (`ActiveObjectiveId`, etc.).
4. **Subtitle Formatting Rules:**
   - **Maximum 2 lines** per subtitle beat (`DialogueUI` `0.92` wide container, `RobotoMono 16px`).
   - **Zero em-dashes (`—`)** in any Indonesian subtitle text (use commas, periods, `...`, or plain hyphens `-`).
   - Natural 1996 rural Central Java Indonesian speech, unhurried cinematic pacing (follow `roblox-cinematic-cutscene`).

## 2. The 6-Point Wiring Checklist

For every new story beat (`Act1B`, `Act1C`, `SQ-02`, `DOC-01`, etc.), wire all applicable layers in order:

1. **`ReplicatedStorage.Shared.ObjectiveData`**
   - Add unique `ObjectiveId`, Indonesian title, `showAllSteps` (`true` for parallel multi-task checklists, `false` for sequential steps), step IDs + counter strings (e.g., `(0/4)`), and waypoint config:
     - *Exploration area:* soft-fade `ZoneTarget` (`label`, `position`/`instanceName`, `radius`, `yOffset`) — never pinpoint exact hidden clues.
     - *NPC talk/escort target:* `isNpcTarget = true` (`instanceNames`, `yOffset = 2.35`, `hideDistance = 5.5`).
   - Confirm **Dual UI Sync**: both `ObjectiveHudController` and `TabMenuController` (`JOURNAL` tab) receive `ObjectiveEvent` updates automatically via `ObjectiveService`.
2. **`ReplicatedStorage.Shared.DialogueData` + `DialogueService` + Dialogue Memory Ledger**
   - Read `.agents/skills/horror-dialogue-memory-ledger/references/dialogue-ledger.md` FIRST to prevent re-introductions, repeated exposition, or secret leaks.
   - Add speaker keys, expression presets (`NpcExpressions`), and `DialogueId` beats.
   - Ensure elderly/Mbah speakers include `"mbah"` in name/key or `IsElderly = true`.
   - Immediately sync `.agents/skills/horror-dialogue-memory-ledger/references/dialogue-ledger.md` after any `DialogueData` or cutscene subtitle edit.
3. **World Triggers, Locks & Clues**
   - Register any new keys in `ReplicatedStorage.Shared.KeyRegistry` and verify matching `KeyId` attributes on target doors (`DoorService` / `LockService`).
   - For non-pickup world clues, set `InspectOnly = true`, `InspectYawDeg` / `InspectPitchDeg`, and ensure `InspectController` notifies the owning server service on close (`InspectClosed`).
   - For `DOC-01..05` photo targets, register in `ReplicatedStorage.Shared.PhotoTargetData` with `NoFlash` / frustum / raycast rules.
   - For anti-sequence-break gates, update `WorldBarrierService` / `StoryLocked` door attributes so premature areas give grounded 1996 feedback instead of invisible walls.
4. **Server Service Orchestration**
   - Keep state transitions server-authoritative via `ObjectiveService` singleton (`SetObjectiveAll`, `CompleteStep`, `UpdateStep`, `UpdateStepsBatch`).
   - Guard against co-op duplicate triggers (if Player A & B both interact simultaneously, advance the beat **once**).
   - Register any new top-level service in `ServerScriptService.ServerMain` deterministic startup order.
5. **Debug Jump (`F8` Chapter Select)**
   - Add the new beat/sub-act into the Studio `F8` Chapter Select menu so QA can jump directly into the beat with the right spawn CFrame, lighting preset, inventory grants, and `ActiveObjectiveId` (remembering `antiCheat:AllowTeleport(player, 4)`).
6. **Intent Layer, Dialogue Ledger & Tracker Sync**
   - Update [context/narrative-objectives/AGENTS.md](../../../context/narrative-objectives/AGENTS.md), sync `.agents/skills/horror-dialogue-memory-ledger/references/dialogue-ledger.md`, and tick completed items in [docs/progress-tracker.md](../../../docs/progress-tracker.md).

## 3. Quick Studio Consistency Validator (`execute_luau` in `Edit`)

Run after adding any new `ObjectiveData` / `DialogueData` entries to catch typos and forbidden em-dashes before Playtest:

```lua
local RS = game:GetService("ReplicatedStorage")
local issues = {}
for _, name in ipairs({ "DialogueData", "ObjectiveData" }) do
	local mod = RS.Shared:FindFirstChild(name)
	if mod and mod:IsA("ModuleScript") then
		if string.find(mod.Source, "\226\128\148", 1, true) then
			table.insert(issues, name .. " contains forbidden em-dash (—)")
		end
	end
end
return #issues == 0 and "OK: 0 narrative formatting issues" or table.concat(issues, "\n")
```
