---
name: blender-modular-kit-recipe
description: >-
  Build high-detail, reference-accurate, procedural modular 3D environment kits and
  grid-assembled buildings in Blender via Python (bpy) recipes, producing closed-solid
  outward-normal meshes, exact sRGB-to-linear PBR baked textures, low-graphics LOD
  variants, clean UVs, and Roblox-ready GLB/FBX exports. Use when creating modular walls,
  doors, windows, roofs, landmarks, props, or multi-building towns for Roblox.
---

# Blender Modular Kit Recipe

Build every architectural piece, landmark, prop, and building as a **high-detail, deterministic Python recipe** in Blender so it matches its reference down to the smallest detail, respects triangle budgets, has zero structural flaws, and can be rebuilt or tweaked in seconds.

Read [references/blender-recipe-architecture.md](references/blender-recipe-architecture.md) for folder layout, `hex_to_linear()` color conversion, exact point-to-point `add_beam()`, roof-eave math, per-island face-orientation validation, and the Cycles PBR bake checklist. Also consult [references/roblox-handoff-checklist.md](references/roblox-handoff-checklist.md) for Roblox MeshPart/`SurfaceAppearance`/FBX-glTF limits and hard-surface/bake diagnostics.

> **Cross-Skill Routing:** Use this skill for architectural kits, enterable Roblox buildings, and procedural props built via `kit_lib.py`. Before modeling a new building or hero prop without multi-angle concept art, generate consistent 1–2 sheet references using **`reference-sheet-generator`** first. For single hero props/weapons/vehicles/characters from concept art, use `blender-image-to-3d`; for precision curved profiles (e.g. ornate Javanese brackets, arched trims, bottles, lanterns), reuse `.agents/skills/reference-modeling/scripts/trace_profile.py` to extract exact 2D contours directly from the reference instead of hand-guessing points.
> **Reusable Interior Prop Library Policy:** For multi-room buildings, keep architectural shells (`exterior_shell`, `interior_walls`, `roof`, `windows`, `glass`, hinged `door_*`) clean and **furnish interiors using standalone, hero-detail reusable furniture/prop assets** (`scripts/blender/pieces/props_interior/` → `ReplicatedStorage.DesaWeningTemplates`) so every prop has high visual craft, crisp dedicated UVs, Roblox GPU instancing across all 14 buildings, and built-in gameplay interactivity:
>   - **Interactive Furniture Contract:** Every wardrobe, cabinet, `bufet`, nightstand, or desk MUST separate **each door individually** (`*_door_L`, `*_door_R`, each with its own hinge origin so players open doors **1 by 1**, never welded together), separate **hollow sliding drawers** (`*_drawer` inside a hollowed bay), and include **real interior shelves (`rak`)** so keys, notes, and loot sit physically inside!

## Non-Negotiable Rules (Lessons Learned — Never Violate)

1. **Recipe-Only Pipeline:** Never rely on unrepeatable manual sculpting or one-off AI 3D mesh generators. Every piece and every building is a self-contained Python script (`bpy`).
2. **Exact Reference Deconstruction (Ruler-First) & Game-Logic Analysis BEFORE Writing Code:**
   - Whenever a reference image exists, **lay a calibrated ruler grid over it first** (using `.agents/skills/blender-image-to-3d/scripts/ruler_overlay.py` or Pillow) and **inspect the ruler-overlaid image (`read_file`)** so you read exact part spans/positions off tick marks instead of eyeballing (ruler-first measurement cuts iteration tokens ~19% and lifts match accuracy from ~86% to ~95%). Sample exact pixel hexes/ratios before writing a single line of geometry:
     - Vertical height fractions (% of total height: ground→counter/deck, deck→eave, eave→ridge, base→capital→crown).
     - Width : Depth : Height ratio (cross-checked against sibling assets on the same turnaround sheet) and exact open vs. closed faces.
     - Exact countable details (number of front/side posts, railing slats, stair treads, molding tiers, roof tile courses, recessed panels, jars/bottles/props, V-ropes, rafter tails).
     - **Do NOT invent contradicting parts** (e.g., do not add unrequested stone footings, extra center posts blocking windows/benches, extra railings, or X-struts that the reference omits).
   - **Pre-Build Roblox Game-Logic & Enterability Analysis (MANDATORY for every structure):**
     - Think like a game designer first! An R15 Roblox player is `~2.0 studs` wide × `~5.5 studs` tall (1–4 player co-op needs breathing room).
     - Every enterable building, stall, kiosk, or room **MUST** satisfy real playable clearances (print & verify them in the script output!):
       - Doorway / entry clear width: **`>= 4.0 studs`** (`4.5–6.0 studs` preferred for co-op & stalls). **Never** build tiny decorative `1.5–2.5 stud` gaps a player cannot enter!
       - Doorway, overhang & awning clear head height: **`>= 7.0 studs`** (`>= 7.8 studs` preferred for camera comfort).
       - Interior walkable clearance (behind counters, hallways, around furniture): **`>= 4.5 studs`** deep/wide so the player can walk inside, turn around, move freely, loot, hide, or peek out windows.
   - When **no** reference image exists, still craft **high architectural/carpentry detail** (real trusses, rafters, stepped tiles, beveled moldings, recessed panels, trim) grounded in real-world construction—never bare primitive stacks.
3. **Exact Color & Spatial Pattern Match (`sRGB -> Linear` Mandatory):**
   - Blender's `Principled BSDF` color inputs operate in **Linear RGB**, NOT sRGB. Passing raw sRGB floats makes colors look **pale/washed-out** in Blender and in baked textures!
   - Always **sample exact pixel hex colors** from the reference image / `docs/art-style-spec.md` and convert via `hex_to_linear("#RRGGBB")` in `kit_lib.py` (use *lit* base albedo values since Roblox `Future` Lighting casts its own shadows).
   - **Match spatial color patterns, not just average color:** check *where* rust patches sit, *which direction* streaks flow (always down-slope along corrugations!), per-plank tonal variation, roof tile soot patches, and localized damp/moss zones.
   - **Reference-Swatch Extraction for Intricate Patterns:** For fine woven/patterned surfaces (rattan cane `anyaman rotan`, batik, carved lattices, patterned tegel) where pure procedural nodes look muddy or fake, extract a clean **un-mirrored direct tile swatch** from the straight-on orthographic reference, project it cleanly (`BOX` projection in Object space or planar UVs — zero center mirror seams), derive its normal/bump map from luminance, and bake hero close-up props at **`2048×2048`**.
   - **Post-Render Numerical RGB Color Gate:** Never declare colors matched by eye alone. Measure the median RGB of matching material patches in the reference vs the Cycles render (e.g. wood leg, rattan panel, plaster wall) and calibrate albedo/brightness until they agree closely.
   - Avoid blurry/blotchy "camo" procedural noise on roofs or plaster; pair structured pattern nodes (`Brick`/plank grain + subtle local `AmbientOcclusion` multiplied into albedo for crisp seams) with directional weathering matching the reference.
4. **Zero Structural Nonsense, Zero Holes, & Open Stair Landings:**
   - **Never guess Euler angles for diagonal members.** Use exact point-to-point `add_beam(bm, p1, p2, w, h)` for knee braces, stair stringers, truss struts, rafters, railings, and ropes so braces can **never** flip upside-down or reverse direction.
   - **No floating roofs, no wall-to-roof gaps, and no floor-slab slits:** Every roof (main, veranda, rear lean-to, side gables) MUST physically seat/embed onto its supporting wall tops, lintel beams, and veranda posts (`>= 0.05–0.25 studs` contact/overlap into soffit — **never** leave a floating gap between a veranda beam/post and its roof!); every floor-to-floor slab edge (`blandar` belt) must overlap both lower and upper wall planes so no horizontal gap appears.
   - **Detailed Interior Ceilings (*Plafon*):** Every enterable room/floor MUST have a finished interior ceiling (*plafon*) with framed wood/plaster panels, grid battens (*lis plafon*), perimeter cornice trim, and exposed beams (cleanly cut out over stairwells) — never leave bare flat slabs or empty attic voids above rooms.
   - **No drooping eaves:** Anchor `EAVE_Z` at the **outermost eave edge (`ROOF_HALF_Y`)**, NOT at the inner post line! Compute `SLOPE_TAN = (RIDGE_Z - EAVE_Z) / ROOF_HALF_Y` and `roof_plane_z(abs_y) = RIDGE_Z - SLOPE_TAN * abs_y`. Clamp every internal truss beam strictly below `roof_plane_z(abs_y)` so **zero** beams ever poke through roof tiles.
   - **Playable Staircases & Open Upper Landings:** Every 2-story staircase must end with a **`>= 4.0 stud` clear upper landing** at the top, **zero** guardrails blocking the exit onto the upper floor, and **zero** lower-floor ceiling beams crossing the stairwell headroom.
   - **Bevel Material Inheritance:** Always assign `mat_index` to newly created faces after `bmesh.ops.bevel` (`for bf in bev.get("faces", []): bf.material_index = mat_index`) so dark wood/roof bevels never inherit slot-0 cream plaster outlines!
5. **Closed Solid, Outward Normals & ZERO Coplanar Z-Fighting Faces (HARD MANDATORY RULE — NEVER VIOLATE!):**
   - Roblox renders **front faces only** by default (backface culling). Every structural piece must be watertight (`non_manifold == 0`), have **positive signed volume on EVERY individual mesh island** (`inverted_islands == 0`), zero negative object scale, and be inspected with viewport `show_backface_culling = True`.
   - Never use Roblox `DoubleSided` as a lazy workaround for flipped normals.
   - **Semantic Selection over Brittle Face Indices:** Never hardcode raw `bmesh` face/edge indices (e.g., `bm.faces[14]`) across boolean cuts or bevels — topology edits reshuffle indices and silently edit or paint the wrong face. Select faces/edges semantically (by normal direction, bounding-box coordinate predicates, or `bmesh` tag/material layers) and verify `non_manifold == 0` immediately after every boolean cut.
   - **STRICTLY FORBIDDEN — ZERO Coplanar / Z-Fighting / Glitching Faces (HARD WARNING):**
     - Overlapping boxes that share the **same plane coordinate** (e.g. corner pilasters flush with wall faces, porch floor slab flush with plinth top/side, tiled wall flush with plinth edge, intersecting roof skirts flush at corners, door frames flush with walls, counter slats flush with post faces, or roof ridge caps sharing planes with tiles) cause **visible flickering / black-and-white glitching / Z-fighting** in both Blender and Roblox!
     - **ALWAYS inset, offset, or cleanly butt-joint every abutting box by `>= 0.015–0.05 studs` (`>= 4–14 mm`)** — NEVER let two boxes share `x`, `y`, `z`, or roof-slope coordinates over any overlapping area:
       - Corner pilasters & bands: step proudly **outward by `0.05–0.12 studs`** (and stop cleanly above plinth top / below eave soffit, or step past plinth face by `>= 0.03 studs`).
       - Wall segments around openings & adjacent corners: butt-joint (`[-HX+WALL_T, +HX-WALL_T]` vs side walls `[±(HX-WALL_T), ±HX]`) or overlap inside the joint cleanly — **never** let two boxes cross each other with shared outer/top/bottom faces!
       - Porch / extension slabs abutting a main plinth: start the porch slab **`0.02 studs` inside or outside** in Z (`-0.02` at bottom & `±0.02` at Y ends, or start cleanly at `X = +HALL_HX`) so neither top, bottom, nor front/back faces are coplanar!
       - Door frames, window frames, louvers, signage, trim, moldings, wudhu tile panels, and astragals: always offset slightly **proud (`>= 0.02–0.04 studs`)** or cleanly **inside (`-0.02 studs`)** relative to adjacent surfaces.
       - Hip/pyramid roof courses & rafters: miter/taper neatly so adjacent faces don't cross coplanarly, and inset ridge hip caps **above** the tile top surface.
     - **Automated Z-Fighting Audit BEFORE Baking:** Every recipe script MUST run a coplanar-face overlap check across all triangulated mesh objects (`abs(dot) > 0.995` and plane distance `<= 0.005 m` with `> 4 mm` 2D overlap) and confirm **`same-facing coplanar overlaps == 0`**, plus visually inspect **every** `mode="angles"` view (`front`, `back`, `left`, `right`, `three_quarter` left & right) for ANY grey/black flickering artifact before baking & exporting!
6. **Strict Budget Compliance & Dual LOD Output:**
   - Always respect `docs/budgets.md` (spend triangles where silhouette matters: stepped roof courses, barrel ribs, recessed frames, chamfers, exposed rafter tails — never waste tris on hidden internal bevels).
   - Output `High` (within tier cap) and `Low` mobile LOD (`<= 35%` tris, same outer collision bounds) with clean non-overlapping Smart-UV islands (`margin >= 0.015`).
7. **Blender 5.x Safe Execution & Selection Hygiene:**
   - Use `Euler((rx, ry, rz), 'XYZ').to_matrix()` (never `Matrix.Euler`).
   - Always call `bpy.ops.object.select_all(action='DESELECT')` and select **only** the target mesh before UV unwrapping, Cycles baking, or GLB/FBX export (prevents `"Object 'Light' is not a mesh"` errors).
8. **Modular Interactive Part Separation & True Transparent Cutout Windows (NEVER Fake Solid Windows!):**
   - **Separate editable/interactive parts as distinct named Blender mesh objects inside the exported `.glb`** (never weld everything dead into one monolithic wall mesh!) so designers/scripts in Roblox Studio can open/close, animate, lock, break, move, or customize them:
     - `<asset>_wall_*`, `<asset>_floor_*`, `<asset>_stairs`, `<asset>_plafon` — **NEVER** merge all 4 exterior walls, multiple floor slabs around a stairwell, or interior partitions into one giant concave `MeshPart`! Roblox `PreciseConvexDecomposition` has a per-mesh hull limit and will silently bridge invisible collision walls across doorways and stairwells on large multi-room shells. Split each wall, floor slab around a stairwell, staircase, and ceiling (`CanCollide = false` on ceilings) into separate mesh objects so every doorway and stair opening has 100% exact walkable collision.
     - `<asset>_door` (or `<asset>_door_<room>`) — hinged wooden door leaf + knob with **object origin placed directly on the hinge axis** (`export_apply=False` in glTF so the hinge pivot is preserved for easy Roblox `TweenService` rotation!).
     - `<asset>_window_frames` / `<asset>_shutters` — removable/hinged window frames, mullions, or shutters.
     - `<asset>_window_glass` / `<asset>_glass` — crystal-clear glass panes (`0.03–0.05 studs` thick closed solid boxes, `0` non-manifold edges, `0` inverted islands).
     - `<asset>_<prop>` (e.g. `pendopo_table`, benches/interior furniture when movable) — independent movable interior props.
   - **Rule for Windows on Enterable Rooms:** Whenever there is an empty/enterable interior behind a window, the wall **MUST have a true open cutout** fitted with **transparent clear glass (`*_glass`)** — **NEVER** stick a solid opaque flat slab/box onto a closed wall pretending to be a window!
   - Hide `*_glass` (and movable doors/props) while baking opaque shell Cycles PBR/AO maps so glass never darkens interior rooms or casts weird baked black rectangles!
   - In Blender, use `Principled BSDF` with **`Alpha = 0.08–0.14`**, **`Roughness = 0.05–0.08`**, **`Transmission Weight = 0.0`** (prevents noisy frosted white refraction scatter in `look`!), subtle neutral tint `#CFD6D4`, and `mat.surface_render_method = "BLENDED"` (Blender 5.x).
   - In Roblox Studio after import, explicitly set every `*_glass` MeshPart to `Material = Enum.Material.Glass`, `Transparency = 0.76–0.82`, `CastShadow = false` so players can look cleanly inside and outside.
9. **Mandatory Multi-Angle Visual Gate, Re-Detailing Pass & User Sign-Off BEFORE Upload:**
   - After baking PBR maps (`1024×1024` `Color`, `Roughness`, `Normal`, `Metallic = 0` for matte), inspect **5–6 views** via Blender `look`: **`front`, `left`, `right`, `back`, `three_quarter` matched to the exact reference camera angle**, plus **zoomed close-ups** of fine details (trims, hinges, signage, glass cases, interiors) because 1–2 cm errors are ~2 px and invisible at full frame.
   - **Camera-Lock First (3/4 Concept Art):** When comparing against a single perspective concept image, match the `look` camera angle/focal length on the overall bounding box & ground line *first* — never warp true architectural proportions (roof pitch, post spacing, doorway height) just to chase a mismatched 3/4 angle. For silhouette-critical pieces, run `.agents/skills/blender-image-to-3d/scripts/compose_review.py --measure` to inspect the Red/Blue DIFF panel and `band_left_diff`/`band_right_diff`.
   - **Banned-Vibe Structured Delta List (Re-Detailing & Pattern Audit Pass):** Never sign off with *"looks good / close enough"*. Write a concrete directional delta list comparing side-by-side against the reference across:
     1. Exact silhouette & height % proportions (check gable slope, eave heights, roof width:slant ratio) **plus interior/recessed detail placement** — a clean outer silhouette can still hide misplaced internal parts.
     2. Exact part counts (zero extra blocking posts, exact jars/bottles/slats/courses/brackets).
     3. Exact color & weathering **pattern placement** (rust band zones, streak direction, individual plank variation, ridge cap brightness).
     4. Small missed details (gable vertical planks, exposed purlin stubs `gording`, tie-beams, shelf lips, bench stretchers, glass clarity).
     5. Playable R15 enterability (doorway `>= 4.0 × 7.0 studs`, interior movement floor `>= 4.5 studs`, zero furniture blocking access).
     6. Zero floating parts, zero clipping/poking beams, zero inside-out faces (`show_backface_culling = True`), strictly `<=` triangle budget.
   - **Fix EVERY flaw found and re-render before showing the user!**
   - **Do NOT upload or overwrite live Roblox Studio assets until the multi-angle + re-detail check passes cleanly AND the user approves (or explicitly requests auto-upload).**

## Workflow

### Step 1: Load Constraints & Deconstruct Reference
1. Read `docs/budgets.md`, `docs/art-style-spec.md`, and `docs/map-grid.json`.
2. Open the asset's concept reference via `read_file` and record its exact height/width ratios, countable parts, open faces, truss style, and sampled hex colors.

### Step 2: Author Recipe Using `kit_lib.py`
- Build geometry using `add_box`, `add_beam(p1, p2)`, `add_cyl`, and `roof_plane_z(abs_y)`.
- Apply `hex_to_linear()` to every color matching the reference.
- Keep `Roughness` matte (`0.85–0.96`) on concrete, plaster, wood, and terracotta.

### Step 3: Automated Geometry Validation
Run `validate_piece(obj, max_tris, require_closed=True)`:
- `nonManifoldEdges == 0`
- `invertedIslands == 0` (per-island signed volume check)
- `hasNegativeScale == False`
- `triangles <= max_tris` (from `docs/budgets.md`)
- `hasUV == True`

### Step 4: Cycles PBR Bake & GLB/FBX Export
- Deselect all objects → select target mesh only.
- Bake `1024×1024` `DIFFUSE` (color-only, `sRGB`), `ROUGHNESS` (`Non-Color`), and `NORMAL` (tangent space, `Non-Color`) with `margin = 8` px into `build/textures/`.
- Bind a single clean baked `Principled BSDF` material (`Metallic = 0.0` for non-metals) and export `.glb` (primary for Roblox Open Cloud & Import 3D auto-`SurfaceAppearance`) and `.fbx` into `build/meshes/`.
- Visually inspect `*_color.png` for Roblox moderation safety (zero accidental text, logos, or blood-like splatters).

### Step 5: Multi-Angle Visual Verification & Mandatory Re-Detailing Pass (`look`)
- Call Blender `look` with `views=["front", "left", "right", "back", three_quarter_matching_ref]` (and an interior/entry view for enterable structures) in `material` shading with `show_backface_culling = True`.
- Compare side-by-side against the reference image. Perform an explicit **re-detailing pass** checking:
  - Color & weathering **pattern** fidelity (rust band placement, streak direction, plank contrast, tile tone).
  - Micro-details that might be missed on first pass (gable planking, purlin stubs, counter overhangs, clear glass showing sharp interior props, bench rungs, interior walls/shelves).
  - **Game-logic enterability** (can an R15 player walk in easily and move around inside?).
- Iterate and re-bake/re-render until all views pass cleanly before requesting user approval.
- **Reuse Proven Exemplars:** Once the first piece/building in a kit is approved, save its ruler measurement table and recipe pattern as the starting exemplar for sibling assets in the same family to cut planning tokens and rework.

### Step 6: Rate-Limit-Safe Roblox Open Cloud Upload & Verified PBR Placement
- Once approved, upload `.glb` via `open_cloud_invoke` (`POST /assets/v1/assets`), poll operation until `done == true` and `moderationState == "Approved"`.
- Record the numeric `AssetId` in `build/asset-ids.json` (never re-upload unchanged assets).
- Insert into Roblox Studio (`insert_asset`), anchor, scale if imported in meters (`1 m = 3.5714 studs`), configure any `*_glass` MeshPart (`Material = Glass`, `Transparency = 0.74–0.82`), set `CollisionFidelity`, snap to terrain, and verify with **`screen_capture` + `get_console_output`**.
- **NEVER leave an untextured/grey mesh in the map or showcase!** If Roblox CDN returns a transient `HTTP 502` on a GLB-extracted texture (disabling `SurfaceAppearance`), upload the 3 baked PNGs individually as `assetType: "Image"` via `open_cloud_invoke` and assign fresh `SurfaceAppearance` (`MetalnessMap = ""`), then re-verify visually via `screen_capture`.

## Common Pitfalls Summary

| Pitfall | Root Cause | Mandatory Fix |
| :--- | :--- | :--- |
| Washed-out / pale textures in Blender | Passing sRGB values to Linear `Principled BSDF` | Always use `hex_to_linear("#RRGGBB")` |
| Squat or stretched silhouette | Guessing dimensions instead of measuring ref | Measure height % fractions & W:D:H ratio first |
| Tiny unenterable doorway / cramped interior | Treating game buildings like miniature props | Verify doorway `>= 4.0 × 7.0` & interior `>= 4.5` studs before coding |
| Opaque frosted white glass hiding props | High `Roughness` or Cycles `Transmission` scatter | Separate mesh, `Alpha 0.12–0.18`, `Transmission = 0`, `BLENDED` |
| Wrong weathering / rust direction or zones | Generic isotropic `TexNoise` | Stretch noise down-slope & match ref spatial band layout |
| Extra blocking posts / missing gable planks | Approximating instead of counting ref elements | Count posts, slats, jars, bottles, planks before building |
| Roof eaves drooping too low | Anchoring `EAVE_Z` at inner post instead of outer eave | Anchor `EAVE_Z` at `ROOF_HALF_Y` |
| Reversed braces / tilted stair stringers | Guessing Euler rotation sign (`+` vs `-`) | Always use point-to-point `add_beam(p1, p2)` |
| Beams poking through clay roof tiles | Truss endpoints placed above roof plane | Clamp strictly below `roof_plane_z(abs_y)` |
| Invisible / hollow faces in Roblox | Flipped/inside-out normals | Per-island `signed_volume > 0` + `Backface Culling ON` |
| `Object "Light" is not a mesh` on bake | Non-mesh object stayed selected in viewport | Call `select_all(action='DESELECT')` before bake |
| Grey untextured model after GLB insert | Transient Roblox CDN `HTTP 502` on sub-texture | Check `get_console_output` + `screen_capture`; upload PNGs directly if needed |
| Blurry pink/green camo roof | Pure `TexNoise` on a flat box | 3D stepped tile courses + vertical ribs + `TexBrick` |
