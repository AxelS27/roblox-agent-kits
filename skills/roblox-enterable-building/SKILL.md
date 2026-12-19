---
name: roblox-enterable-building
description: End-to-end architectural standard for designing, building, verifying, and shipping Steam-quality enterable Roblox buildings and multi-room houses in Blender and Roblox Studio. Enforces live active-Blender execution (no headless when Blender is open), interior/exterior symmetry, clear hallways/stairwells, convex-split hitboxes, detailed plafon ceilings, reusable door/window kits, and full PBR baking.
---

# Roblox Enterable Building & House Pipeline (Steam-Quality Standard)

Use this skill whenever designing, modeling, revising, or importing **any enterable building or multi-room house** for Roblox Studio. Pair with `reference-sheet-generator` (2-sheet exterior + interior cutaway) and `blender-modular-kit-recipe` (`kit_lib.py` closed-solid & color rules).

---

## 1. Live Active-Blender Rule (MANDATORY)

- **Never run Blender headless (`--background`) if an active Blender instance is connected via MCP!**
- Before building or revising any 3D building/prop:
  1. Call `blender -> get_scene_info`.
  2. If Blender MCP responds, execute the build/update **directly inside the user's active Blender session** (`execute_blender_code`), switch 3D viewports to `MATERIAL` shading with `show_backface_culling = True`, and frame the building so the user can watch, orbit, and inspect live.
  3. Only fall back to headless Blender for heavy `--bake` / render passes if needed — AND **ALWAYS open the resulting `*_master.blend` directly into the user's live Blender viewport (`bpy.ops.wm.open_mainfile` + `MATERIAL` shading + `show_backface_culling = True`) BEFORE presenting the QA review or asking to upload to Roblox Studio!** Never skip loading the finished model into the user's live Blender viewport.
- **Never upload to Roblox Studio** until multi-angle renders & live Blender inspection pass cleanly AND the user approves.

---

## 2. Exterior & Interior Symmetry / Alignment Contract

Every building must look balanced and intentional from **BOTH outside AND inside**:

1. **Dual-Side Opening Audit:** Check every door and window from both the exterior elevation and the interior room view.
   - Center doors/windows on their room wall whenever possible, or maintain clean intentional wall margins (`>= 1.5–2.0 studs` from adjacent perpendicular corner walls — **never** jam a door flush against a room corner on one side while leaving huge empty wall on the other).
   - Never allow an interior partition wall to split a window, overlap a door *kusen* (casing), or clip into a hallway doorway.
   - **No Freestanding Interior Pillars (MANDATORY):** Do **NOT** place freestanding pillars/columns (*saka*) inside house interiors — they obstruct 4-player movement and furniture layout. Use exposed overhead timber ceiling beams (*blandar*) on the ceiling instead.
2. **Moulded *Kusen* (Door Casings) on Both Sides:** Every exterior **and** interior doorway must have a proper proud wooden *kusen* casing framing both faces of the wall.
3. **Single Front Entrance Rule (MANDATORY):** Every new enterable building (`B01` and all subsequent buildings) must have **ONLY ONE exterior entrance door (the front door)**. Do **NOT** add back doors or side exterior exit doors.
4. **Porch & Room Light Switch Placement Rule (MANDATORY):**
   - **Never** place the porch/veranda light switch outside on the exterior wall. Always mount it **inside** the house right next to the front door, paired side-by-side with the entry room switch.
   - Always mount interior light switches on the **latch/handle side** of doorways (never behind the hinge/swing arc or behind furniture) at `~4.3 studs` above the floor.
5. **Flush Closed Doors:** Double doors must meet cleanly at the center (`width - 0.01`, zero visible daylight gap down the middle) with a center astragal trim.
6. **Cohesive Facade Materials:** Avoid sudden pitch-black wood walls on upper floors over light plaster that read as disconnected dark boxes in Roblox `Future` Lighting; use cohesive plaster/brick/timber palettes with dark wood reserved for *blandar* belts, corner pilasters, *kusen*, shutters, and balconies.

---

## 3. Playable 4-Player Co-op Clearances & Stairwell Rules

Target avatar: R15 (`~2.0 studs` wide × `~5.5 studs` tall, 1–4 players co-op):

| Element | Minimum Clear Dimension (Final Studio Studs) | Notes |
| :--- | :--- | :--- |
| **Hallways & Corridors** | `>= 7.5 studs` wide | Two players can pass comfortably; doors centered in hallway |
| **Single Doorway** | `>= 4.8 W × 8.2 H` | Zero partition/frame obstruction |
| **Double Front Doorway** | `>= 6.0 W × 8.5 H` | Centered on veranda & living room entry |
| **Clear Ceiling Height** | `>= 11.5 studs` (1F & 2F) | Accommodates `9.7-stud` wardrobes + 1st-person camera comfort |
| **Staircase Width** | `>= 5.2 studs` | `16–18` smooth treads (`<= 0.85 stud` rise per step); **MUST use smooth invisible collision ramp** (never collide directly on stepped treads!) |
| **Upper Stair Landing** | `>= 4.5 studs` clear depth | Guardrail MUST stop at top step; zero ceiling beams crossing headroom |

**Smooth Staircase Collision Rule (ZERO Climbing / Stutter):**
- Never leave `CanCollide = true` directly on a stepped `*_stairs` MeshPart in Roblox — R15 Humanoids will trigger `Climbing` state or stutter-hop on discrete step risers!
- Always set `*_stairs.CanCollide = false` (visual treads/handrails only) and place a **single smooth invisible `Part` ramp (`StairCollisionRamp`, `Transparency = 1`, `CanCollide = true`, `Anchored = true`)** flush along the step nose-line from bottom tread to upper landing, plus invisible guardrail blocker `Part`s along the open stair side.

---

## 4. Convex-Friendly Mesh Separation (100% Accurate Roblox Hitboxes)

Roblox `PreciseConvexDecomposition` has a per-MeshPart convex hull cap. Merging all 4 exterior walls, floor slabs around a stairwell, or all interior partitions into **one giant concave `MeshPart`** causes Roblox to silently bridge invisible collision walls across doorways and stairwells!

**Mandatory Mesh Split for Every Enterable Building:**
- `<id>_plinth_floor1` — plinth, steps, 1F floor slab
- `<id>_wall_front_1f`, `_back_1f`, `_left_1f`, `_right_1f` — each exterior wall as its own MeshPart
- `<id>_wall_front_2f`, `_back_2f`, `_left_2f`, `_right_2f` — each 2F exterior wall as its own MeshPart
- `<id>_floor2_main`, `_floor2_frontL`, `_floor2_backL` — separate pure-convex slabs framing the stairwell opening
- `<id>_stairs` — staircase treads, stringers, handrails, and open-exit guardrail
- `<id>_veranda`, `<id>_balcony` — exterior porch posts/umpaks/beams & balcony deck/railings
- `<id>_int_<room>` — each interior partition wall as its own MeshPart
- `<id>_plafon` — detailed 1F & 2F ceilings (`CanCollide = false` in Roblox so it never blocks camera or stairwell)
- `<id>_roof` — hipped/limasan roofs with 3D *genteng* tile ribs, *kerpus* caps, and exposed *usuk* rafter tails
- `<id>_windows` & `<id>_glass` — `b18_glass` set to `Material.Glass`, `Transparency = 0.78`, `CastShadow = false`

**Mandatory Studio Hitbox Audit:** After importing into Roblox Studio, set `CollisionFidelity = Enum.CollisionFidelity.PreciseConvexDecomposition` on all structural walls/floors/stairs/roofs, `CanCollide = false` on `*_plafon`, and run a Luau `workspace:Raycast(..., RespectCanCollide = true)` audit through **every doorway** and **vertically up every stairwell** to confirm `CLEAR`.

**Mandatory Pre-Completion Blender QA Gate (NEVER Skip Before Presenting to User):**
1. **Side-by-Side Reference Comparison:** Render the exact 4 angles matching Sheet A (`Front Ortho`, `Right Ortho`, `3/4 Front-Right`, `3/4 Back-Left`) and composite them **side-by-side with the reference sheet** so the user can verify 1:1 silhouette, proportions, materials, and opening counts.
2. **Zero-Gap, Zero-Overlap (No Z-Fighting) & Zero-Floating Structural Audit:** Inspect floor slab seams (e.g. L-wing plinths and 2F landing-to-main slabs must meet **flush at `0.00` gap AND `0.00` coplanar overlap** — overlapping two boxes at the exact same `Z` top height causes shimmering Z-fighting stripes in Roblox!), stair stringers/newel posts, 2F balustrades, roof-to-wall intersections, and interior hallways (`>= 7.5 studs` for 4-player co-op). Never mark a build finished while any gap, Z-fighting overlap, floating part, or penetration remains.
3. **Every-Room Interior Screenshot Check:** Render and inspect **every single room** (including 1F living/middle/kitchen/porch and every 2F hallway/bedroom) before presenting the build as finished.
4. **Recursive Self-Audit Loop (Until Perfect):** Never stop at a single check! Inspect every rendered image critically with `read_file`; if ANY defect appears (speckled Y-wall/ceiling shaders, bright floors, gaps, floating parts, roof penetrations, or vibe mismatch), fix it, re-bake, re-render, and re-inspect **recursively** until all exterior & interior views pass cleanly before telling the user it is done.

---

## 5. Watertight Joints, Zero Floating Roofs & Detailed Ceilings (*Plafon*)

1. **Zero Floating Roofs, Wall Gaps, or Interior Roof Penetration:** Every veranda post, lintel beam, tie-beam, rear lean-to wall, and side gable MUST physically touch/embed into its roof soffit (`>= 0.10–0.25 studs` overlap). Conversely, whenever a lower 1-story wing's roof meets an adjacent 2-story wall (L-shape / stepped roofs), set that joining side's overhang to **`0.0`** so *genteng* tiles NEVER poke through the wall into interior rooms or stairwells!
2. **Solid Staircases, Grounded Balustrades & Point-to-Point Handrails:** Never leave floating stair treads or floating 2F railings! Always build 2 solid side stringers (*ibu tangga*) from the 1F floor to the 2F slab, ground bottom/top newel posts on the floors, use `kit_lib.add_beam(bm, p_bot, p_top, ...)` for sloped handrails (never manual `Euler` angles that can invert the slope!), and seat 2F balustrades solidly on the 2F floor slab with a bottom rail flush on `F2_Z`. Always inspect inside the stairwell in Blender before upload.
3. **Co-Planar Canopy Extensions:** Any projecting balcony canopy or dormer must continue the exact mathematical slope of the main roof (zero mismatched angles or protruding horizontal battens).
4. **Perimeter *Blandar* Belts Only:** Floor-to-floor exterior belt bands (`blandar`) must be 4 perimeter strips around the outer walls — **never** a solid slab spanning the interior/stairwell!
5. **Detailed Interior Ceilings (*Plafon*):** Every floor must have a finished ceiling with recessed cream/wood panels, dark teak grid battens (*lis plafon*), beams, and perimeter cornice molding (cleanly cut out over stairwells).
6. **Bevel Material Inheritance:** Always assign `mat_index` to newly created bevel faces (`for bf in bev.get("faces", []): bf.material_index = mat_index`) so beveled wood/roof edges never inherit slot-0 white/cream plaster outlines.

---

## 6. Steam-Quality Geometry Budget, Calm Materials & 2048px PBR Baking

- **Steam-Quality Triangle Budget (All Enterable Houses):** Do **NOT** use low-poly flat boxes for hero buildings! Target **`35,000 – 85,000 tris`** per complete enterable house across separated convex MeshParts:
  - **Individual 3D Beveled Planks / Exposed Brick / Pilasters:** Model real 3D vertical timber planks (`bevel_studs = 0.03–0.05`, subtle depth jitter) or corner pilasters/mouldings so `Future` lighting catches real edges and shadows instead of flat walls.
  - **Real 3D *Genteng* Roof Tiles & *Kerpus* Caps:** Build overlapping tile courses, ribbed tile profiles, rounded/chamfered *kerpus* ridge caps, and exposed *usuk* + *reng* rafters.
  - **Recessed *Krepyak* Louvers & Braces:** Model real tilted louver slats inside shutter frames, diagonal knee braces (*skoor*) on veranda posts, and moulded *kusen* / architraves.
- **Calm Floor Tiles (*Tegel*):** Use large-format, low-contrast warm stone/cream *tegel* tiles (`Scale ~ 1.15`, thin muted grout) — never busy high-contrast tiny checkerboards that cause eye strain while walking.
- **High-Res Full PBR Bake (`2048×2048` `SurfaceAppearance`):** Never export raw Blender procedural nodes to `.glb`, and never bake giant walls at `512×512` (which looks blurry/blocky). Bake **`2048×2048`** (`Color`, `Roughness`, `Normal`, `16` Cycles samples, strong `Bump` normal depth `0.40–0.65` + `Ambient Occlusion` crevice dirt) for exterior walls, roofs, and main interiors, and `1024×1024` for smaller sub-parts. Always drive wood-grain `Wave` shaders with **`UV` coordinates** (never single-axis `Object` bands like `bands_direction="X"`, which turn perpendicular side walls into speckled noise!).

---

## 7. Room Function & Architectural Logic (MANDATORY Audit Before Modeling)

Think through the **real-world function and privacy** of every single room before placing any window or door:

- **Kamar Mandi (Bathroom):** **NEVER** place a standard or low-sill window! Use either a solid exterior wall or a small high privacy ventilation louver (*bovenlicht* / *lubang angin* at `sill >= 6.8` Blender studs / `~2.1m` above floor, `~2.6W × 1.0H`) so nobody can peek in. Always use `Door_Bathroom_1996` (lower *krepyak* moisture vent).
- **Gudang (Storage Room):** Enclosed & dim — **NO** standard exterior windows (solid wall or tiny high vent only). Always use `Door_Wood_Plank_1996`.
- **Dapur (Kitchen):** Back/side service door (`Door_Wood_Plank_1996` or `Door_Single_Panel_1996`) + optional smaller counter-height ventilation window for cooking smoke.
- **Kamar Tidur (Bedrooms):** 1–2 standard *krepyak* louvered windows on exterior walls, private `Door_Single_Panel_1996`.
- **Ruang Tamu / Keluarga (Living / Dining):** Generous front/side *krepyak* windows, `Door_Double_Front_1996` (with open *bovenlicht* transom) on main entrance.

---

## 8. Reusable Door, Window & Interior Prop Library Policy (NO Hardcoded Doors in Building GLBs!)

- **NEVER Build/Export Doors Inside a Building GLB:** Because we already have our approved **Reusable Door Kit** in `ReplicatedStorage.DesaWeningTemplates.DoorsAndWindows`, **every new building recipe MUST omit all doors and door *kusen* frames** and only leave clean, standardized open wall cutouts that tuck the wall edge **safely inside the *kusen* jambs & header** (preventing plaster peeking under beveled headers or blocking open *bovenlicht* transoms!):
  - **`Door_Double_Front_1996`** (`119000729210820`, includes upper *bovenlicht* transom): Leave **`6.30 W × 10.00 H`** Blender cutout (`+0.30 W` tucked behind `0.42` jambs; `10.00 H` keeps the entire `8.62–9.87` transom 100% open to light/air while tucking plaster cleanly behind the `9.85–10.21` top architrave!).
  - **`Door_Single_Panel_1996`** (`120066286294706`): Leave **`5.10 W × 8.25 H`** Blender cutout (`+0.30 W` tucked behind jambs; `8.25 H` tucked `0.25` studs above the `8.00` inner header and `0.39` studs below the `8.64` architrave cap — zero Z-fighting, zero plaster peeking!).
  - **`Door_Wood_Plank_1996`** (`90272748326268`): Leave **`5.10 W × 8.25 H`** Blender cutout (rural wooden houses, storage/gudang, kitchen).
  - **`Door_Bathroom_1996`** (`100327826756169`): Leave **`5.10 W × 8.25 H`** Blender cutout (bathrooms).
  - Benefits: 1× upload + Roblox GPU instancing across all 14 houses, `1024×1024` hero PBR detail on every door, consistent `DoorService` hinge pivots & lock prompts, and faster house builds!
- **Furnish with Reusable Interior Props & Per-House Variation:** Keep house shells clean and furnish rooms in Roblox Studio using the approved `4.5x`-scaled 1996 interior prop library (`InteriorPropsShowcase_1996` / `DesaWeningTemplates`).
  - **Distinct Curtain, Wall Art & Shoe Rack Per House:** Always vary curtain `SurfaceAppearance.Color` across houses (e.g., Vintage Sage-Olive `196,218,192`, Faded Terracotta `224,186,168`, Dusty Blue `186,204,222`, Warm Cream `235,226,206`, Muted Maroon `210,175,175`), vary painting/photo frame placement & tint, and vary `Rak Sepatu` slipper/shoe counts & colors (e.g., 1–2 pairs for solo/mechanic, 4–5 pairs for family/Lurah, 0–1 dusty pair for abandoned houses) so no two houses feel copy-pasted.
  - **Translucent Cabinet Glass:** Any display cabinet with glass panes (`pajangan_glass_L/_R`, etc.) MUST export glass panes as separate MeshParts (`Material.Glass`, `Transparency = 0.62–0.70`, `CastShadow = false`) so players can see shelves/items inside.
  - **Indoor Rain Blocking:** Always set `*_plafon.CanQuery = false` (paired with `RainController` `RespectCanCollide = true`) so upward roof raycasts hit the solid `*_roof` / `*_floor2_*` above and never let rain fall inside rooms.

---

## 9. Moody Horror Interior Lighting & Per-Room Light Switch Standard

- **NEVER Use Bright Showroom Lighting:** This is a 1996 survival horror game. Indoor tungsten bulbs MUST stay dim and moody (`Brightness = 0.35–0.60`, `Range = 20–28`, warm amber-tungsten `255, 202, 140`) so corners stay shadowed and the player's **Flashlight** remains essential.
- **Physical Per-Room Light Switches (`wall_saklar_lampu`):** Every room MUST have its own wall-mounted switch **inside that room** next to its doorway (never hidden behind an interior partition wall; height `Z ≈ 4.6` Blender studs), tagged `"InteractiveLightSwitch"` for the OOP `LightSwitchService` (`Custom [F]` prompt, mechanical click SFX, zero duplicate scripts).
  - **Clean, Short Switch Labels (NO Dashes/Em-Dashes):** Always set `RoomName` to a short, elegant, dash-free room label (e.g., `"Lampu Ruang Tamu"`, `"Lampu Teras"`, `"Lampu Dapur"`, `"Lampu Lorong Lt. 2"`, `"Lampu Kamar Utama"`). Never use long verbose prefixes or `—`/`-` dashes in prompt labels.
- **Line-of-Sight Policy on Prompts:**
  - **Switches, Fuse Boxes & Single Doors:** Keep `RequiresLineOfSight = true` (mount wall switches/fuse boxes on a `+0.20`-stud front `Attachment` `PromptAttach`) so prompts NEVER bleed through solid walls.
  - **Double Doors (`Door_Double_Front_1996`):** When using a single centered `CenterPromptAttach` at the middle seam between `Leaf_L` and `Leaf_R` (with `Leaf_R.DoorPrompt.MaxActivationDistance = 0`), set `RequiresLineOfSight = false` (`MaxActivationDistance = 8`) so the opposite leaf's `MeshPart` never blocks line-of-sight from outside or off-center angles.
- **5 Horror Lamp States (`LampState` Attribute):** Mix states intentionally across every house for tension:
  1. **`Normal`** — Toggles ON/OFF cleanly (start most interior rooms `IsOn = false` so players enter dark rooms with their flashlight and flip switches as they explore).
  2. **`Flicker`** — Unstable 1996 village wiring with erratic horror flicker & faint buzz (ideal for hallways, bathrooms, or storage rooms).
  3. **`Dim`** — Dying filament (`Brightness ~ 0.22–0.28`, deep orange-amber glow).
  4. **`Broken`** — Dead bulb / shorted wire; clicking switch plays a dry click and refuses to light (`"Lampu rusak"` feedback).
  5. **Master Fuse Box (`wall_kotak_sekring`, `HouseId`):** Optional house-wide breaker that cuts or restores power to all switches sharing that `HouseId` (also hookable by horror events for sudden blackouts or house-wide flickers).

---

## 10. Interior Immersion Standard (Audio, Micro-Motion & 1996 Storytelling)

Every finished enterable house MUST go beyond static furniture and include these 3 grounded immersion layers (zero duplicate per-house scripts — drive behavior via CollectionService tags & shared services/controllers):

### 10.1 Audio & Spatial Ambience (Verified Creator Store Foley Only)
- **Live Wall Clock (`Living_JamDinding` / tagged `"WallClock"`):** Subtle 3D spatial ticking loop (`RollOffMinDistance = 4`, `RollOffMaxDistance = 24`, low volume `~0.14–0.20`) so silent rooms feel taut and alive.
- **Indoor vs. Outdoor Acoustic Contrast:** Rely on `AmbienceController` / `RainController` indoor room-tone & muffled exterior weather; ensure `*_plafon.CanQuery = false` so overhead roof raycasts detect indoors reliably.
- **Flicker Bulb Electrical Buzz:** Any switch with `LampState == "Flicker"` MUST play a subtle spatial bulb buzz (`9112823813`) / electrical crackle (`9116275998`, `9116276051`) synced to its lit/flicker state inside `LightSwitchService`.

### 10.2 Micro-Motion & Grounded 1996 Details
- **Physical Switch Toggle Feedback:** When `LightSwitchService` toggles an `"InteractiveLightSwitch"`, subtly tilt/toggle the switch visual (or toggle indicator) alongside the mechanical click SFX so the switch visibly reflects ON/OFF state.
- **CRT TV Standby LED & Ambient Glow:** Every `TvToggle` CRT TV should have a tiny dark-red standby LED (`Neon`, subtle `0.06` stud dot) visible in pitch dark when OFF, and cast a soft cool-blue ambient screen glow (`PointLight` / `SurfaceLight`) onto nearby walls when ON.
- **Subtle Dust Motes (`ParticleEmitter`):** Attach ultra-subtle, slow-drifting warm dust motes (`Rate = 1.5–2.5`, tiny `Size = 0.04–0.08`, low opacity `0.78–0.92`) under hero ceiling lamps (Living Room, Dining Room, 2F Hallway) so air feels aged and humid without cluttering sightlines.
- **Gentle Curtain Breeze (Tagged `"InteriorCurtain"`):** Client-driven subtle sway (`±1.2°–2.0°` slow sine wave) on window curtains so rooms feel subtly alive at night.

### 10.3 Environmental Storytelling (1996 Rural Central Java)
- **"Recently Vacated" Everyday Props:** Include small grounded 1996 touches per house — a 1996 wall calendar with a circled date, a handwritten note near the fuse box (e.g., noting a shorted storage lamp), newspapers/clippings on the living room table, and varied shoe counts/colors on the veranda rack.
- **Exterior Silhouette Spill:** Add very faint cool moonlight/veranda spill (`Brightness = 0.08–0.14`) through front transom vents (*bovenlicht*) or shuttered windows so rooms retain readable architectural silhouettes even when all interior lights are OFF.
