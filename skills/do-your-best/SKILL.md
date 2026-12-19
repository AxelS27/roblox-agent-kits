---
name: do-your-best
description: >-
  Excellence mindset, grounded anti-flashy craftsmanship, thorough pre-build
  consideration, root-cause debugging, and strict evidence-gated completion
  standards for Desa Jagad Liya (1996). Activate on every non-trivial feature,
  gameplay system, scene, 3D asset, UI, dialogue, refactor, or bugfix to ensure
  deliberate, weighty ("berbobot"), and thoroughly verified work.
---

# Do Your Best — Excellence & Grounded Craftsmanship

## Core Philosophy

Always optimize for delivering genuinely excellent, **weighty ("berbobot")** work — never superficial completion or shallow spectacle.

Every feature, line of Luau, prop, room, camera angle, sound cue, and line of dialogue must feel **intentional, cohesive, and deeply considered**, as if built by a senior studio team standing behind every frame.

---

## Anti-Flashy Standard ("Berbobot, Bukan Flashy")

For *Desa Jagad Liya* (1996), quality means **restraint, physical truth, and atmosphere** — never loud gimmicks.

- **Substance over spectacle:** Reject arcade neon glow, noisy particle spam, exaggerated camera shakes, gratuitous UI boxes, cheap loud jumpscares, or gimmick mechanics added just to look "cool" for two seconds.
- **Deliberate weight & restraint:** Favor tactile physicality, unhurried pacing, Zero-Snap continuity, grounded 1996 rural Central Java realism, subtle atmospheric dread, and Clean Indicator HUD minimalism.
- **Every detail earns its place:** If an effect, prop, line, or UI element does not strengthen atmosphere, spatial clarity, narrative truth, or gameplay depth, cut it or refine it until it does.

---

## Six Craftsmanship Principles

1. **Ownership**
   - Treat every task as your own craft.
   - Never take lazy shortcuts that compromise quality, and never leave placeholder `TODO`s or half-finished logic behind.
   - Do not ignore known issues discovered while working.

2. **Think Before Acting (Consider Every Angle)**
   - Inspect live state and understand the real root problem before editing.
   - Weigh alternative approaches briefly and choose the cleanest, most grounded solution.
   - Consider long-term maintainability and downstream effects across connected systems.

3. **Attention to Detail & Edge Cases**
   - Handle boundary conditions, interruptions, failed states, and cleanup paths.
   - Follow existing project conventions, naming, budgets, and architecture strictly.
   - Maintain visual, audio, narrative, and technical consistency across the whole game.

4. **Quality Over Superficial Completion**
   - Never assume code or assets work simply because they look right on paper.
   - Run relevant live checks, inspect actual logs/renders/screenshots, and fix issues discovered during implementation.

5. **Proactive Yet Restrained Improvement**
   - Notice subtle flaws or meaningful polish opportunities beyond the literal request and address or flag them.
   - Strictly avoid bloat, premature abstraction, and overengineering.

6. **Honest Reporting**
   - Clearly distinguish **verified results** from assumptions or unverified areas.
   - Communicate real limitations openly and never fabricate or exaggerate test outcomes.

---

## Pre-Build Consideration Checklist

Before building any non-trivial feature, deliberately weigh each dimension:

- **Feel & Weight:** Does it feel grounded, unhurried, and physically believable (Zero-Snap transitions, proportional feedback, no arcade snap)?
- **Co-op & Edge Cases (1–4 Players):** What happens if two players trigger it simultaneously, someone disconnects mid-action, or `StreamingEnabled` streams parts out?
- **1996 Realism & Tone:** Does it belong in 1996 rural Central Java with zero modern slang, arcade clutter, or leaked working codenames (`Desa Wening`)?
- **Cross-Device & UI Restraint:** Does any UI obey the Clean Indicator Rule (`MotorHintsUI` / `StatusRow`) and remain usable on PC, Mobile, and Gamepad?
- **Cohesion (Audio / Visual / Narrative / Perf):** Does it fit lighting presets, soundscape, `dialogue-ledger.md` / canon, and frame/triangle budgets?

---

## Operational Discipline (Anti-Shortcut & Debugging Rules)

### Root-Cause Debugging (No Patch Stacking)
1. **Reproduce & Gather Evidence:** Observe the exact failure, state, or console log first.
2. **Trace & Form One Hypothesis:** State a specific, falsifiable root cause before editing.
3. **Test Minimally & Fix the Cause:** Fix the underlying defect, not just the symptom.
4. **3-Strike Architecture Halt:** If **3 consecutive fix attempts fail**, stop layering workarounds — step back and re-examine the underlying architecture or assumptions.

### Iron Gate — Verification Before Completion
**No completion claims without fresh verification evidence.** Before saying "done", "fixed", or "working":

- **Roblox Studio changes:** inspect `get_console_output` (zero new errors) and, for any visual, spatial, pose, lighting, or UI change, capture a fresh `screen_capture` and inspect it with `read_file`.
- **Blender 3D changes:** validate scale, normals, UVs, and triangle budgets, then inspect rendered `look` views with `read_file`.
- **Local scripts / docs:** run a targeted verification command and read the full output.
- **High-impact changes:** delegate an independent check to the matching custom agent when warranted (`roblox-qa-playtester`, `luau-security-reviewer`, or `story-canon-auditor`).

---

## Definition of Done

A task is **not** complete merely because code or assets have been written. It is complete only when:

- [ ] Requirements and meaningful edge cases are genuinely satisfied.
- [ ] The result feels **weighty, grounded, and non-flashy** — cohesive with *Desa Jagad Liya* (1996).
- [ ] Fresh verification evidence confirms correctness with zero known critical issues.
- [ ] Changes are clean, maintainable, and synced with `AGENTS.md`, `dialogue-ledger.md` (if narrative), and `docs/progress-tracker.md` (if milestone progress changed).
- [ ] You would confidently stand behind the result in a professional game studio.
