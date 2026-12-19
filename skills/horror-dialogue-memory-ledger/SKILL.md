---
name: horror-dialogue-memory-ledger
description: Living dialogue memory ledger and mandatory canon-sync protocol for Desa Jagad Liya (1996). Tracks every live in-game dialogue sequence (DialogueData, PrologueCutsceneController, Act1IntroController), who has already met/introduced themselves, which facts and warnings were already spoken, which secrets remain locked per beat, and legacy placeholder warnings. MUST be read before drafting or editing any dialogue, and MUST be updated immediately whenever any in-game dialogue or docs/story-master.md changes.
---

# Dialogue Memory Ledger & Canon-Sync Protocol — *Desa Jagad Liya* (1996)

This skill is the **persistent narrative memory** of *Desa Jagad Liya* (1996). Pair it with `horror-dialogue-conversation-craft` (writing craft) and `roblox-cinematic-cutscene` (camera/letterbox/UI).

- **Ledger File (Read & Maintain):** [references/dialogue-ledger.md](references/dialogue-ledger.md)
- **Authoritative Story Bible:** [docs/story-master.md](../../../docs/story-master.md) (v2.7)
- **Live Studio Sources:**
  - `ReplicatedStorage.Shared.DialogueData`
  - `StarterPlayer.StarterPlayerScripts.Core.PrologueCutsceneController`
  - `StarterPlayer.StarterPlayerScripts.Core.Act1IntroController`
  - *(Any future Act cutscene controllers containing hardcoded subtitles/narration)*

---

## 1. Mandatory Read-Before-Write Protocol

**NEVER write, pitch, or edit a single line of in-game dialogue before reading [references/dialogue-ledger.md](references/dialogue-ledger.md).**

Before drafting any scene, check all 4 gates against the ledger:

1. **Identity & Meeting Gate:** Has Raka ALREADY met this NPC? Has the NPC ALREADY introduced themselves? Has Raka ALREADY told them his name/profession?
   - **Forbidden:** Re-introducing characters who already met (`"Kenalkan, saya..."`, `"dari tadi saya belum kenalan..."`) or pretending an earlier conversation never happened.
2. **Anti-Repetition Gate (Already-Spoken Facts):** Check the **End-of-Beat Knowledge Snapshot** for the immediately preceding beat.
   - **Forbidden:** Re-explaining facts the NPC *just* told Raka one beat ago (e.g., in Act 1B at `B17`, NEVER re-explain from scratch that the vehicle is at the workshop, the spark plug got waterlogged, or the west tunnel collapsed — Mas Darma ALREADY stated all three in `Act1_KangDarma_Intro`!). Always **advance** the information with new physical details or emotional subtext.
3. **Epistemic Secret Gate (Not-Yet-Known Facts):** Check the **Locked / Forbidden Until Beat X** list.
   - **Forbidden:** Leaking names, years, or lore before the canonical discovery beat (e.g., NEVER say `"Laras"` before Bu Lastri in Act 1C; NEVER say `"Ratna"` or `"1981"` before their reveal beats).
4. **Legacy Placeholder Gate:** Check Section 5 of the ledger before reusing an old `DialogueData` ID. Several pre-Act-1A placeholder sequences (`NPC_KangDarma`, `Ambient_MasBagus`, etc.) conflict with newer live canon and must be replaced or updated before wiring.

---

## 2. Mandatory Every-Time Sync Rule

**Zero-Drift Law:** Whenever ANY of the following happens, you **MUST** update [references/dialogue-ledger.md](references/dialogue-ledger.md) **in the exact same turn** (before replying done):

1. Any sequence is added, edited, renamed, or deleted in `ReplicatedStorage.Shared.DialogueData`.
2. Any hardcoded cutscene subtitle or narration is added or edited in `PrologueCutsceneController`, `Act1IntroController`, or a new Act controller.
3. Any lore, timeline, character relationship, or beat reveal order is updated in [docs/story-master.md](../../../docs/story-master.md).
4. A legacy placeholder sequence in `DialogueData` is promoted to live canon (move it out of Section 5 into its chronological Act section!).

### What to Update on Every Sync
1. Update the **Sync Header** (date, total `DialogueData` sequence count, `story-master.md` version).
2. Update the **Character Meeting & Identity Matrix** (Section 1) if any new introduction, reveal, or name exchange occurred.
3. Add or edit the exact sequence ID + verbatim lines/facts in the **Chronological Dialogue Ledger** (Section 2).
4. Update the **End-of-Beat Knowledge Snapshot** (`ALREADY KNOWN` vs `STILL LOCKED`) for that beat so the *next* beat's writer has exact memory.
5. Run the **Live Studio Sync Audit** (Section 3 below) to verify zero drift.

---

## 3. Live Studio Sync Verification (`execute_luau` in `Edit`)

Run this read-only snippet via Roblox Studio MCP `execute_luau` whenever syncing or auditing `DialogueData` to list every live sequence ID, count, VO status, and flag any forbidden em-dash (`—`) or `"Kang Darma"` drift:

```lua
local RS = game:GetService("ReplicatedStorage")
local ddMod = RS.Shared:FindFirstChild("DialogueData")
local dd = require(ddMod)

local ids = {}
for id in pairs(dd.Sequences) do
	table.insert(ids, id)
end
table.sort(ids)

local warnings = {}
for _, id in ipairs(ids) do
	local seq = dd.Sequences[id]
	for i, ln in ipairs(seq.lines) do
		local txt = tostring(ln.text or "")
		if string.find(txt, "\226\128\148", 1, true) then
			table.insert(warnings, string.format("EM-DASH: %s[%d]", id, i))
		end
		if string.find(string.lower(txt), "kang darma", 1, true) or string.find(txt, "Kang.", 1, true) then
			table.insert(warnings, string.format("KANG-DRIFT: %s[%d] -> %s", id, i, txt))
		end
	end
end

return string.format(
	"LIVE_SEQUENCES=%d\nIDS=%s\nWARNINGS(%d):\n%s",
	#ids,
	table.concat(ids, ", "),
	#warnings,
	#warnings == 0 and "(none)" or table.concat(warnings, "\n")
)
```
