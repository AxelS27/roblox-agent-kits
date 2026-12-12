---
name: roblox-stylized-art-direction
description: >-
  Establish and enforce a cohesive hand-painted stylized art direction (anime, watercolor,
  painterly) for a Roblox map across programmatic brush textures, Roblox Studio lighting,
  fair role-based set dressing, and seamless map-edge framing (including Roblox 6-face
  skybox orientation). Use when matching 3D assets to concept art, authoring stylized
  textures/materials, tuning Roblox Lighting, dressing rooms/streets, or hiding map edges.
---

# Roblox Stylized Art Direction

Make every texture, room, light source, and horizon in Roblox Studio look like it was **painted by the same artist on the same day** as the approved concept art—without plastic shine, tiled repetition, or Roblox moderation issues.

Read [references/lighting-skybox-and-painting.md](references/lighting-skybox-and-painting.md) for the `art-style-spec.md` template, programmatic flat-brush stroke parameters, Roblox 6-face skybox orientation fixes, and Luau lighting/graphics-tier scripts.

## Non-Negotiable Rules

1. **Match the Concept Art Above All:** Never eyeball colors from memory. Sample exact hex/RGB values from the approved style picture and lock them in `docs/art-style-spec.md`.
2. **Painterly Texture Discipline:**
   - **One locked color family per material** (e.g., walls use only 4–5 warm sibling hues).
   - **Flat base → subtle directional strokes:** Start every surface as one flat color, then layer soft-ended strokes with a consistent lean/direction. Each stroke shifts by only **one small value/hue step** from the paint beneath—never harsh high-contrast jumps.
   - **Per-surface variation:** Give each wall/piece its own slight tint mix so an entire street reads like one painting rather than a repeating tile.
   - **No painted cast shadows:** Let Roblox's sun and lamps cast real shadows. For tight crevices/undercuts where light cannot reach, paint a subtle **chromatic shadow tint (e.g., lavender/cool indigo), never neutral gray or black**.
   - **Dual glaze:** Apply a pale edge glaze on protruding edges and a subtle darker glaze in corners/cracks.
   - **Matte finish (zero plastic shine):** Set `Roughness` high (`0.85–1.0`) and `Metalness = 0` on non-metals.
   - **No lazy textures:** Never use raw procedural Perlin noise, raw linear gradients, or unedited AI-generated textures. Author strokes mathematically (start, length, angle, width, color, bristle strands) through a brush engine.
3. **Roblox Moderation Pre-Check:** Visually inspect **every** texture and icon before uploading to Roblox. Reject anything containing accidental text, third-party logos, or red/dark splatters that could be mistaken for blood.
4. **Fair Set Dressing & Mobile Safety:**
   - Dress every room according to its function in small clusters of **3–5 props**, always preserving a **clear running lane**.
   - Gameplay cover objects must remain **identical across all graphics tiers**.
   - Small non-gameplay decorative clutter (jars, cushions, papers) must be tagged (`GraphicsTier = "Detail"`) so low-graphics mobile clients hide them automatically.
5. **Seamless Map Edges:** Always inspect from the highest reachable roof. Never leave empty gray void visible.

## Workflow

### Step 1: Extract & Lock `docs/art-style-spec.md`
Inspect the approved concept art and record:
- Locked color families per material (walls, ground, roofs, accents, wood, fabric).
- Accent placement rules (e.g., turquoise band restricted to ground-floor base).
- Crevice/shadow hue (e.g., lavender instead of gray) and matte roughness bounds.
- Forbidden visual motifs (text, logos, blood-like red splashes, glossy plastic).

### Step 2: Programmatic Brush Texture Pipeline
1. Generate albedo (and optional subtle roughness/normal) maps using stroke-list scripts rather than noise or raw AI textures.
2. Produce **3–5 subtle hue/value variants** per major architectural material so adjacent walls never repeat.
3. Verify each texture visually against `docs/art-style-spec.md` and run the Roblox moderation safety check before batch upload.

### Step 3: Tune Roblox Studio Lighting & Render Atmosphere
Configure `game.Lighting` via Roblox MCP (`execute_luau`):
- Set `Lighting.Technology = Enum.LightingTechnology.Future` so interior lamps cast real shadows.
- Match `OutdoorAmbient` and `Ambient` to the concept art's shadow hues (e.g., cool lavender-blue outdoors, warm lavender under roofs).
- Slightly **dim sun `Brightness`** compared to default so bright painted walls never clip/burn to pure white and brush strokes remain legible.
- Add grounded atmosphere details: `Atmosphere` haze, warm practical lamps inside rooms, subtle sunbeams through windows, and dust motes at wall bases.

### Step 4: Role-Based Set Dressing (Interiors & Streets)
1. **Interiors:** For each building in `docs/map-grid.json`, place role-appropriate prop clusters (3–5 items per cluster + anchor items like rug and lantern). Verify a continuous `>= 6–8 stud` clear running lane through every doorway and room.
2. **Streets & Plazas:** Replace gray-box cover markers with diegetic cover (market stalls facing plazas, carts, crates, barrels) matching the exact gameplay cover bounding box.
3. **Graphics-Tier Tagging:** Tag cover as `GameplayCover = true` (always visible) and small clutter as `GraphicsTier = "Detail"` (hidden on low graphics).

### Step 5: Hide the Edge of the Map
Build all four layers around the playable perimeter:
1. **Perimeter Wall:** Encloses the town boundary cleanly.
2. **Seamless 6-Face Painted Skybox:** Paint the sky as one cohesive artwork, slice into 6 faces, and apply **Roblox skybox face-orientation correction** (see `references/lighting-skybox-and-painting.md`) so clouds never slice in half at seams.
3. **Layered Painted Backdrops:** Place flat painted backdrop cards outside the wall (distant towns, hills, fortresses) like theater flats.
4. **Atmospheric Edge Mask:** Add moving dust/fog/sandstorm layers in front of remaining open horizon gaps so the world feels continuous from every rooftop.

### Step 6: Side-by-Side Concept Match QA
1. Capture Studio screenshots (`screen_capture`) at:
   - Ground-level street view.
   - Interior room view (checking lamp shadows + clear lane).
   - Highest rooftop vantage point (checking skybox seams + backdrops + horizon).
   - Mobile/low-graphics view (verifying detail clutter hides while cover stays identical).
2. Compare screenshots side-by-side against the concept art. If anything looks glossy, blown out, repetitive, or out of palette, tune the spec/recipe and re-verify before marking done.

## Output Checklist
- [ ] `docs/art-style-spec.md` locks palettes, matte roughness, shadow hue, and accent placement.
- [ ] Textures generated via brush-stroke rules (no noise/gradients/raw AI textures) and pre-checked for Roblox moderation safety.
- [ ] `Lighting` configured (`Future`, chromatic ambient, non-clipped sun, real lamp shadows).
- [ ] Rooms dressed by role in 3–5 prop clusters with clear running lanes; `Detail` props toggle off on low graphics while `GameplayCover` stays identical.
- [ ] Rooftop screenshot confirms seamless skybox, backdrops, and zero empty void.
