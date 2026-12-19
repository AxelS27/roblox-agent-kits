---
name: roblox-stylized-art-direction
description: >-
  Establish and enforce a cohesive grounded semi-realistic matte PBR art direction
  (or custom concept-matched palettes) for a Roblox map across programmatic PBR textures,
  UV-guided texturing, Roblox Studio lighting, fair role-based set dressing with
  DetailProp tagging, and seamless map-edge framing (including Roblox 6-face skybox
  orientation). Use when matching 3D assets to concept art, authoring matte textures/materials,
  tuning Roblox Lighting, dressing rooms/streets, or hiding map edges.
---

# Roblox Art Direction & Matte PBR Standards

Make every texture, room, light source, and horizon in Roblox Studio look cohesive with the approved concept art (`docs/art-style-spec.md` — for *Desa Jagad Liya* (1996), grounded semi-realistic 1996 rural Central Java matte PBR, never glossy plastic, neon glow, or flashy spectacle).

Read [references/lighting-skybox-and-painting.md](references/lighting-skybox-and-painting.md) for the `art-style-spec.md` template, programmatic surface texture parameters, Roblox 6-face skybox orientation fixes, and Luau lighting/graphics-tier scripts.

## Non-Negotiable Rules

1. **Match the Concept Art Above All:** Never eyeball colors from memory. Sample exact hex/RGB values from the approved style picture and lock them in `docs/art-style-spec.md`.
2. **Grounded Matte PBR Texture Discipline:**
   - **One locked color family per material** (e.g., weathered plaster walls `#8D8679` with 3–4 subtle sibling hues and light moss tint near ground bases).
   - **Per-surface variation:** Give adjacent walls/pieces subtle value/moss variations so streets read organically rather than repeating clones.
   - **No painted cast shadows:** Let Roblox `Future` Lighting cast real shadows from sun and porch lamps. Use subtle cool-slate/moss AO only in deep crevices — never pure flat black or neutral harsh gradients.
   - **Matte finish (zero plastic shine):** Set `EnvironmentSpecularScale <= 0.15`, architectural `Roughness` high (`0.85–0.98`), and `Metalness = 0` on non-metals.
   - **Authoritative texture workflows (no lazy textures):** Author textures either via **programmatic matte PBR recipes** (`scripts/blender/`) OR disciplined **UV-guided texture painting** (`uv-guided-texturing`) grounded strictly in `docs/art-style-spec.md`. Never use raw unedited Perlin noise, raw linear gradients, or glossy/flashy unedited AI slop.
3. **Roblox Moderation Pre-Check:** Visually inspect **every** texture and icon before uploading to Roblox. Reject anything containing accidental text, third-party logos, or red/dark splatters that could be mistaken for blood.
4. **Fair Set Dressing & Mobile Safety:**
   - Dress every room according to its function in small clusters of **3–5 props**, always preserving walkable clearance (`>= 4.5 studs`, R15 doorways `>= 4.0–5.0 studs`).
   - Gameplay cover objects (`GameplayCover = true`) must remain **identical across all graphics tiers**.
   - Small non-gameplay decorative clutter (pots, sandals, bottles, jars, papers) must carry the **`CollectionService` tag `"DetailProp"`** so low-graphics mobile clients hide them automatically via `MobileOptimizer`.
5. **Seamless Map Edges:** Always inspect from the highest reachable vantage point. Never leave empty gray void visible.

## Workflow

### Step 1: Extract & Lock `docs/art-style-spec.md`
Inspect the approved concept art and record:
- Locked color families per material (plaster walls, exposed brick, terracotta roof, teak wood, concrete, damp asphalt, tin roof, tropical foliage).
- Warm tungsten vs cool atmospheric shadow palette (`#FFB85C` vs `#526673` for *Desa Jagad Liya*).
- Matte roughness bounds (`0.85–0.98` architectural) and subtle cool-slate/moss crevice AO.
- Forbidden visual motifs (plastic shine, neon glow, accidental text, logos, blood-like red splashes).

### Step 2: Programmatic PBR / UV-Guided Texture Pipeline
1. Generate albedo (and optional roughness/normal) maps using reproducible Blender/Python recipes or `uv-guided-texturing` matched to `docs/art-style-spec.md`.
2. Produce **3–5 subtle hue/value variants** per major architectural material so adjacent walls never repeat.
3. Verify each texture visually against `docs/art-style-spec.md` and run the Roblox moderation safety check before batch upload.

### Step 3: Tune Roblox Studio Lighting & Render Atmosphere
Configure `game.Lighting` via Roblox MCP (`execute_luau`):
- Set `Lighting.Technology = Enum.LightingTechnology.Future` so interior and porch lamps cast real shadows.
- Match `OutdoorAmbient`, `Ambient`, and `Atmosphere` to the approved phase presets in `docs/art-style-spec.md` (Morning, Dusk, Evening, Midnight) with cool blue-slate shadows (never pure flat black).
- Keep sun `Brightness` controlled so matte walls never clip to pure white and surface detail remains legible.
- Add grounded atmosphere details: misty `Atmosphere` haze, warm amber practical lamps (`#FFB85C`) inside rooms and porches, and subtle dust motes where appropriate.

### Step 4: Role-Based Set Dressing (Interiors & Streets)
1. **Interiors:** For each building in `docs/map-grid.json`, place role-appropriate prop clusters (3–5 items per cluster + anchor items). Verify continuous `>= 4.5 stud` walkable clearance through hallways and around furniture (`>= 4.0–5.0 studs` clear doorways).
2. **Streets & Plazas:** Place grounded diegetic cover matching the intended gameplay cover bounding box.
3. **Graphics-Tier Tagging:** Tag solid cover as `GameplayCover = true` (always visible) and small non-gameplay clutter with `CollectionService` tag **`DetailProp`** (`CanCollide = false`, `CanQuery = false`, `CanTouch = false`, `CastShadow = false`; hidden on low graphics by `MobileOptimizer`).

### Step 5: Hide the Edge of the Map
Build layered framing around the playable perimeter:
1. **Perimeter Terrain / Treeline:** Continuous forested valley hills and ridges enclosing the village boundary cleanly.
2. **Seamless 6-Face Overcast Skybox:** Slice into 6 faces and apply **Roblox skybox face-orientation correction** (see `references/lighting-skybox-and-painting.md`) so clouds never slice in half at seams.
3. **Distant Backdrop Silhouettes:** Place distant hill/treeline silhouettes beyond the perimeter ridges to preserve depth.
4. **Atmospheric Edge Mask:** Use misty `Atmosphere` haze so the valley feels continuous from every attic or upper floor.

### Step 6: Side-by-Side Concept Match QA
1. Capture Studio screenshots (`screen_capture`) at:
   - Ground-level street view.
   - Interior room view (checking real lamp shadows + clear walkable lane).
   - Highest vantage point (checking skybox seams + forested horizon + zero void).
   - Mobile/low-graphics view (verifying `DetailProp` clutter hides while `GameplayCover` stays identical).
2. Compare screenshots side-by-side against `docs/art-style-spec.md`. If anything looks glossy, flashy, blown out, repetitive, or out of palette, tune the spec/recipe and re-verify before marking done.

## Output Checklist
- [ ] `docs/art-style-spec.md` locks palettes, matte roughness, cool-slate/moss shadow hue, and lighting presets.
- [ ] Textures generated via reproducible PBR recipes or `uv-guided-texturing` (no lazy noise/gradients/glossy AI slop) and pre-checked for Roblox moderation safety.
- [ ] `Lighting` configured (`Future`, grounded phase presets, non-clipped sun, real lamp shadows).
- [ ] Rooms dressed by role in 3–5 prop clusters with `>= 4.5 stud` walkable clearance; `DetailProp` clutter hides on low graphics while `GameplayCover` stays identical.
- [ ] Highest-vantage screenshot confirms seamless skybox, forested perimeter hills, and zero empty void.
