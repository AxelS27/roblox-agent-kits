---
name: horror-level-investigation-design
description: Engine-agnostic horror level design, spatial wayfinding, key-state reachability graphs (anti-softlock verification), teach-before-test mechanic loops, and grounded environmental puzzle design. Use when planning map layouts, room-to-room exploration, key/lock progression, shortcuts, anti-sequence-break barriers, or investigative puzzles.
---

# Horror Level & Investigation Design Standard

A level is a sequence of intended experiences delivered through space. Distilled from top level-design engineering practices (`awesome-gamedev-agent-skills/level-design`) tailored for interconnected investigative horror maps (like *Desa Jagad Liya*'s 20+ village buildings).

## 1. Golden Workflow: Metrics -> Blockout -> Graph Check -> Dress Last

1. **Measure Real Player Metrics First:** Base every doorway, corridor, stair, sightline, and sprint escape distance on measured controller constants (`WalkSpeed`, `SprintSpeed`, `CrouchSpeed`, R15 capsule width, stamina duration) — never eyeball dimensions.
2. **Validate Space Before Art:** Always playtest gray-box geometry and confirm navigation, sightlines, and pacing *before* spending time on final 3D modeling or interior set-dressing.
3. **Separate Critical Path, Golden Path & Loops:**
   - *Critical Path:* Mandatory rooms/clues needed to finish the chapter.
   - *Looping Shortcuts:* Use Resident Evil-style **one-way barred doors** (`IsBarredFromInside`) and unlockable gates so late-game backtracking shrinks travel time and rewards spatial mastery.

## 2. Key-State Reachability Check (Zero Softlocks)

Connectivity alone is NOT proof of playability — a flood-fill says two rooms are connected even when a key sits behind its own locked door!
Before implementing any multi-building key/clue chain, model rooms + exits + required keys/tools as a directed state graph `(room, held_items)` and verify:
- **Forward Reachability:** Starting from the chapter spawn with starting gear, every mandatory key, tool, clue, and chapter exit is reachable in valid order.
- **Return Reachability:** No one-way drop, locked door, or trigger strands a player permanently away from required items or teammates.
- **Anti-Sequence-Break Naturalism:** Gate premature zones with grounded world obstacles (freezing river current, chained bridge gate, thick *Pedut* fog, barred shutters, NPC warnings) rather than invisible walls.

## 3. Diegetic Wayfinding (Guide With Light & Sightlines, Not Walls)

Lost players break horror tension into boredom. Guide navigation silently without glowing arcade arrows:
- **Light as Magnet:** A single warm amber porch lamp (`#FFB85C`), lit doorway crack, or distant lantern naturally pulls player eyes across dark slate-blue fog.
- **Landmarks & Silhouettes:** Give each zone a tall, unmistakable skyline anchor (Pendopo roof, Musholla dome, Old Banyan tree, Village Gate) readable from afar even in dusk/fog.
- **Leading Lines:** Mud wheel tracks, roadside stone bollards (`PatokJalan`), power lines, fences, and blood/mud trails steer movement unconsciously.
- **Clear Landmark Naming:** Give every building a distinct visual identity and diegetic signage (warung banner, bengkel sign, SD papan nama) so players build a mental map effortlessly.

## 4. Teach -> Develop -> Twist -> Test Loop

Never test a survival mechanic under lethal pressure before teaching it safely:
1. **Teach (Zero Risk):** First encounter with a mechanic (e.g., 35mm camera, barred door, hiding spot, fuel pour, lantern) happens in a calm space where failure has zero penalty.
2. **Develop:** Combine the mechanic with exploration or mild unease (dark room, distant noise).
3. **Twist / Pressure:** Re-use the same mechanic under active threat or constraint (e.g., photographing or unlocking while a stalker patrols nearby, or running low on battery/kerosene).

## 5. Grounded Environmental Puzzle Design

Horror puzzles must deepen immersion, never feel like arbitrary school math dropped into a haunted house:
- **Diegetic Logic:** Every puzzle fits the setting (restoring a house fuse box, finding a padlock combination from a dated journal/calendar, tuning an FM radio to a hinted frequency, fueling a generator/motorcycle).
- **2+ Clue Redundancy:** Always provide clear visual/text signposting so attentive players deduce the solution without guessing blindly, while avoiding hand-holding popups.
- **No Pacing Dead-Stops:** Keep clue-to-lock travel tight (`<= 45–90s` walk) and maintain subtle atmospheric tension (ambient cues, weather shifts, distant presence) while solving so dread never evaporates completely.
- **Cold Playtest Audit:** Test the entire beat *without* using debug teleports or prior designer knowledge — note the first confusing fork or dead-end and fix it with lighting/sightlines.
