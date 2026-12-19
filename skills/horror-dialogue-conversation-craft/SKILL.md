---
name: horror-dialogue-conversation-craft
description: Natural, unhurried, plot-consistent 1996 Indonesian dialogue and NPC-player conversation writing craft for Desa Jagad Liya (1996). Enforces Epistemic Knowledge Gates (anti-omniscience), causal callback/handoff threading, 4-stage micro-arcs, silent beats, distinct character voice fingerprints, subtext over exposition, anti-AI-slop filtering, context-aware re-talk lines, and pre-ship plot-hole auditing. Use whenever writing, editing, expanding, or reviewing any NPC conversation, player thought/monologue, radio broadcast, or story dialogue in DialogueData.
---

# Horror Dialogue & Natural Conversation Craft (1996)

Pair this skill with `horror-dialogue-memory-ledger` (mandatory persistent memory of every live in-game line, character introduction, and already-spoken fact) and `roblox-cinematic-cutscene` (which owns camera framing, 11% letterbox, locks, and subtitle UI). This skill owns **the writing itself**: making every conversation feel like real 1996 Central Javanese people talking — unhurried, interconnected, emotionally grounded, and 100% logically consistent with what the player actually knows.

> **Mandatory Step 0 (Read Ledger First & Sync Every Time):** Before writing or pitching a single line, read `../horror-dialogue-memory-ledger/references/dialogue-ledger.md` so you never re-introduce characters who already met or repeat exposition just spoken in the previous beat. After editing any dialogue in Studio or `docs/story-master.md`, update `dialogue-ledger.md` in the same turn.

---

## 1. Epistemic Knowledge Gate (Anti-Omniscience — Mandatory First Step)

**Never write a single line of dialogue before mapping who knows what at this exact beat:**

1. **What Raka (Player) ALREADY knows** — strictly limited to clues, cutscenes, and conversations the player has *already experienced* before this line (never leak future info from `docs/story-master.md`).
2. **What Raka MUST NOT know yet** — explicitly list forbidden names, locations, times, and lore terms (e.g., before meeting Bu Lastri in Act 1C, Raka only knows *"anak kecil yang hilang"*, NEVER `"Laras"`; before checking the wall clock, Raka cannot know it is `15.30`; before hearing it from an NPC or sign, Raka cannot know the village's name or history).
3. **What the NPC knows (Anti-Omniscient NPC & No "Sok Kenal"):** Never let an NPC know private facts about Raka that they could not possibly have observed or heard yet (e.g., a stranger like Mas Bagus cannot open with *"Sama-sama ketahan longsor ya?"* before Raka tells him!). Every first meeting between strangers MUST breathe naturally (*sapaan sopan → saling kenal / konfirmasi → barulah topik muncul organik*, never an instant 2-line exposition dump).
4. **What the NPC knows but DELIBERATELY WITHHOLDS** — in a secretive 1996 rural village, locals do not dump dark village history onto a stranger on first meeting. They deflect, soften, or reveal only what feels socially safe or forced by evidence.
5. **1996 Historical Grounding (Zero Modern Anachronisms):** Rural Central Java 1996 has NO cellphones / mobile "sinyal" — villagers rely on VHF HT walkie-talkies because there are no telephone lines (`telepon kabel`) in the valley, 35mm film cameras, cassette recorders, kerosene lamps, and tube radios/TVs.

> **Golden Rule:** Raka and the player discover every fact **at the exact same moment**. Raka must never be one step ahead of the player.

---

## 2. Causal Threading & 4-Stage Conversation Micro-Arc

Every conversation must interlock seamlessly with the beat before it and the beat after it:

- **Causal Callback (Anchor to What Just Happened):** Open by acknowledging the immediate physical/story reality (rain just eased, waking up dizzy, the key just found at Pos Pantau, what Mas Darma mentioned earlier, an item Raka is holding). Never feel like an isolated floating cutscene.
- **Natural Human Handoff (Never MMO Quest-Giver Speak):**
  - *Bad:* `"Pergilah ke rumah Bu Lastri di selatan dan cari 3 petunjuk."`
  - *Good:* `"Kalau Mas beneran mau dengar soal semalam, coba mampir ke rumah Bu Lastri di ujung selatan. Pelan-pelan aja ya, Mas... beliau masih belum tenang."`
- **4-Stage Micro-Arc (No Rushing Straight to Lore):**
  1. **Grounding / Small Talk:** Physical state, room detail, weather, polite 1996 hospitality (*teh hangat, badan masih pegal, hujan nggak berhenti*).
  2. **Probe & Friction:** Raka asks cautiously; NPC hesitates, checks surroundings, or gives a polite half-answer.
  3. **Turn / Partial Reveal:** Triggered by trust, empathy, or a concrete clue Raka brings — reveal **one piece** of truth, never the whole mystery at once.
  4. **Lingering Exit:** End with quiet unease, a subtle warning, or an unanswered detail — never a robotic `"Sampai jumpa!"`.

---

## 3. Unhurried Human Pacing & Silent Beats

Real humans do not trade neat exposition paragraphs like robots:
- **Include natural human friction:** hesitation (`"Sebentar, Mas..."`), echoing a shocking detail (`"Pingsan... dari semalam?"`), trailing off (`"Dulu pernah ada kejadian, tapi... ah, nggak usah dibahas dulu."`), self-correction, and quiet disbelief.
- **Silence Is Dialogue:** Before an emotional or taboo answer, leave a deliberate **`pauseAfter` (`0.9–1.3s`)** paired with an `emotion`/`gesture` or `CloseUp_NPC` cut so the player *feels* the character deciding whether to speak.
- **One Idea Per Beat (Max 2 Lines):** Never cram 3 facts into one subtitle. Split into a real back-and-forth exchange where Raka reacts between pieces.

---

## 4. Character Voice Fingerprints (1996 Rural Central Java)

If you hide the speaker's name, the player should still recognize who is talking:

| Character | Speech Cadence & 1996 Voice Markers | Guardrails |
| :--- | :--- | :--- |
| **Raka** *(Young 1996 journalist)* | Rational, polite Indonesian (`Mas`, `Mbah`, `Bu`, `Pak`), confirms concrete details, observant; gradually rattled as logic fails. | Never omniscient, never melodramatic, never talks like a modern Gen-Z streamer. |
| **Mas Darma** | Warm, neighborly, light Central Javanese particles (`toh`, `lho`, `nggak usah sungkan`, `pelan-pelan aja`); protective, grows careful when village past comes up. | Always **`Mas Darma`** (never `Kang Darma`); warm without becoming goofy comic relief. |
| **Mbah Ningsih / Elders** | Slow, sparse sentences, understated warnings, speaks in quiet hints and lived memory rather than direct answers. | Never lectures in long paragraphs; keep lines short, weighted, atmospheric. |
| **Bu Lastri** | Anxious, sentences occasionally break under grief/fear, hyper-focused on her child's safety, distrustful until empathy lands. | Avoid theatrical soap-opera screaming; quiet tremor is scarier and more human. |
| **Pak Lurah / Pak Slamet** | Composed, formal 1996 village-official tone, polite deflection, steers outsiders away from sensitive areas. | Never cartoon-villain evil; sounds reasonable on the surface, unsettling underneath. |

---

## 5. Subtext Over On-the-Nose Exposition

- **Never explain what the scene already shows:** If the lights just died or a door slammed, don't write `"Wah, lampunya mati! Ini pasti ada hantu!"` — write a quiet, grounded reaction (`"...Lho? Sekringnya turun lagi?"`).
- **Contradiction Between Words & Body Language:** Let an NPC say `"Di sini aman kok, Mas, paling angin malam aja"` while glancing nervously toward the window (`Suspicious`/`Worried` + `Warn` gesture). Players feel dread 10x stronger when *they* spot the lie.

---

## 6. Anti-AI-Slop Filter (Strictly Forbidden Phrases)

Reject and rewrite immediately if any line contains:
- **Translated-English / AI stiffness:** `"Aku mengerti kekhawatiranmu"`, `"Kita harus mengungkap kebenaran di balik misteri ini"`, `"Ini sangat mengerikan"`, `"Jangan khawatir, semuanya akan baik-baik saja"`, `"Apakah kamu yakin?"` (prefer `"Mas yakin mau ke sana malam-malam?"`).
- **Meta-game language:** `"Selesaikan misi"`, `"Cek jurnal"`, `"Cari petunjuk di area ini"`.
- **"As You Know, Bob" dumps:** Two characters explaining shared history neither would naturally state aloud.
- **Formatting violations:** Any em-dash (`—`), subtitles exceeding 2 lines, or inconsistent local terms (`Kasur` not `Dipan`, `Mas Darma` not `Kang Darma`).

---

## 7. Context-Aware Follow-Ups & Co-op Continuity

- **Non-Repetitive Re-Talk Lines:** After an NPC's main cutscene finishes, interacting with them again must NOT replay the full cutscene and must NOT feel dead. Author 1–2 short, grounded follow-up lines reflecting the **current active objective** (e.g., a gentle nudge or quiet worry).
- **Clue/Item-Aware Branches:** Whenever a player could inspect a clue or hold a key item before speaking to an NPC, include a reactive beat acknowledging it so the village feels attentive and alive.
- **1–4 Player Co-op Grace:** Keep phrasing natural whether played solo or with teammates nearby (avoid lines that break immersion if another player is standing next to Raka).

---

## 8. Pre-Ship 6-Point Dialogue Audit (Run Before Writing to `DialogueData`)

1. **Knowledge Leak Check:** Does ANY line mention a name, place, time, or lore fact the player hasn't encountered yet?
2. **Causal Continuity Check:** Does it connect cleanly to the previous scene and hand off naturally to the next objective?
3. **Pacing & Breath Check:** Are there quiet beats (`pauseAfter`), reactions, and room to breathe (no rushed exposition walls)?
4. **Voice Distinction Check:** Cover the speaker names — does each character sound unmistakably like themselves?
5. **1996 Read-Aloud Check:** Spoken aloud in natural 1996 Indonesian, does every line sound like a real human (zero AI/translated stiffness)?
6. **Technical Format Check:** Every line `<= 2 lines`, `0` em-dashes (`—`), paired with `emotion`, `gesture`, `cameraShot`, `cutscene = true`, and `lockPlayer = true` on all `Speech` scenes.
7. **Ledger Sync Check:** After writing to `DialogueData` or any cutscene controller, immediately sync `../horror-dialogue-memory-ledger/references/dialogue-ledger.md` and run its Studio sync audit.
