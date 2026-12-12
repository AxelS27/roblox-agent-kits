---
name: roblox-map-grid-blockout
description: >-
  Plan a Roblox map on a strict grid, build a plain gray-box blockout in Roblox Studio via MCP,
  and balance lanes, travel timing, sightlines, cover, and optional box-destruction structure
  before any 3D models or textures are created. Use when starting a new Roblox map, prototyping
  level layout, balancing FPS/arena routes, or auditing blockout playability.
---

# Roblox Map Grid Blockout

Build and validate a fun, fair, grid-locked gray-box map in Roblox Studio **before** spending time on 3D art, meshes, or textures. If the boxes are not fun and balanced, the finished art will not be either.

Read [references/grid-and-destruction-spec.md](references/grid-and-destruction-spec.md) for the `map-grid.json` schema, semantic color legend, and Luau verification/destruction templates.

## Non-Negotiable Rules

1. **Plan First, Build Second:** Produce the grid plan (`docs/map-grid-plan.md` + `docs/map-grid.json`) and wait for explicit user approval before spawning parts in Roblox Studio.
2. **Pure Gray-Box Only:** Use only primitive `Part` / `WedgePart` geometry with `SmoothPlastic` material and muted semantic colors. Zero custom meshes, zero textures, zero decorative props.
3. **Strict Grid Snapping:** Every floor, wall, building footprint, and cover block snaps to the chosen grid unit (default `8 studs` per cell; wall height `12–16 studs` per story).
4. **Fairness & Clearance:**
   - Competitive team travel time to primary objectives must be balanced (target delta `<= 0.5s`).
   - Walkable lanes must be at least `1 cell` (`8 studs`) wide; R15 doorways at least `5 x 7.5 studs`.
   - Gameplay cover placement must be intentional and symmetrical/fair in value.
5. **Proof Before Done:** Never mark a blockout finished without capturing top-down and player-eye screenshots via Roblox MCP (`screen_capture`), reporting measured travel times and sightline checks, and confirming zero console errors (`get_console_output`).

## Workflow

### Step 1: Lock the Map Contract
Confirm or propose (tagging AI additions as `[PROPOSAL]` vs `[CONFIRMED]`):
- **Game mode & player count** (e.g., 12v12 FPS, co-op dungeon, open hub).
- **Grid dimensions & cell size** (e.g., `40 x 32 cells` at `8 studs/cell` = `320 x 256 studs`).
- **Key landmarks:** Spawn zones, 2–3 primary fight/objective areas, flanking lanes, and verticality (rooftops, underground/cisterns).
- **Building roster:** Count, distinct footprints (`L`, `U`, `H`, `Courtyard`, `Split`), story count, and functional role for each building.
- **Cover budget:** Target number of cover positions across streets and plazas.
- **Destruction mode:** Whether walls/floors/columns must be tagged as destructible structural boxes.

### Step 2: Author the Grid Plan & Get Approval
Write two files in the project's `docs/` folder:
1. `docs/map-grid-plan.md`: Human-readable overview with an ASCII grid map, building roster table, lane diagram, and expected travel times.
2. `docs/map-grid.json`: Machine-readable grid definition (follow the schema in `references/grid-and-destruction-spec.md`) so both Roblox blockout scripts and future Blender building recipes read the exact same source of truth.

Stop and ask the user to review and approve the plan before executing Step 3.

### Step 3: Build the Gray-Box in Roblox Studio
Verify Roblox Studio MCP is connected (`get_studio_state`), then generate the blockout via `execute_luau`:
- Create a clean container hierarchy under `Workspace/MapBlockout`:
  - `Ground`, `Buildings/<BuildingId>`, `Cover`, `Spawns`, `Objectives`, `Perimeter`.
- Make the builder script **idempotent** (destroys and rebuilds `Workspace/MapBlockout` cleanly from the grid spec so iterations never leave orphaned parts).
- Apply semantic gray-box colors from `references/grid-and-destruction-spec.md`.
- If destruction is enabled, stamp every structural box with attributes: `StructuralId`, `BuildingId`, `Story`, `StructuralHP`, and `SupportGroup`.

### Step 4: Test & Balance (Routes, Bots, Sightlines, Clearance)
Run automated checks in Studio via `execute_luau` (and `start_stop_play` when testing live movement/bots):
1. **Route & Timing Audit:** Compute `PathfindingService` paths from each spawn to every objective. Record distance (studs) and travel time at the game's base `WalkSpeed`. Flag any team asymmetry `> 0.5s`.
2. **Bot Flow Test (for combat/multiplayer maps):** Spawn temporary test bots or simulate multi-agent pathing across lanes. If bots funnel into a single street, widen or add flanking lanes.
3. **Sightline Audit:** Raycast between opposing spawns and across primary lanes at eye height (`+4.5 studs`). Flag unintended spawn-to-spawn sightlines or overly dominant sniper corridors.
4. **Clearance & Collision Audit:** Verify no doorway, stair, or room lane blocks an R15 character (`2 x 5 x 1` studs bounding box with comfortable sprint margin).

### Step 5: Visual Verification & Iteration
1. Capture at least **3 screenshots** using `screen_capture`:
   - Top-down overview matching the grid plan.
   - Ground-level player perspective along a main street/objective.
   - Highest reachable vantage point (to inspect verticality and sightlines).
2. Check `get_console_output` for script warnings or errors.
3. Present the screenshots, timing table, and any flagged issues to the user.
4. When adjustments are requested (e.g., *"shift Team A's lane 2 cells east"*), update `docs/map-grid.json` first, rebuild cleanly, re-verify, and log the change in `changelog.md`.

## Output Checklist
- [ ] `docs/map-grid-plan.md` and `docs/map-grid.json` created and approved.
- [ ] `Workspace/MapBlockout` built cleanly on-grid with zero meshes/textures.
- [ ] Travel-time balance table, lane distribution, and sightline audit reported.
- [ ] Top-down and player-eye screenshots verified with zero console errors.
- [ ] Changes recorded in `changelog.md` before moving to modular 3D art.
