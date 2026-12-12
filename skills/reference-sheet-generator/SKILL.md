---
name: reference-sheet-generator
description: Generate consistent multi-angle 2D architectural and prop reference sheets (1 or 2 paired sheets: exterior turnaround + interior cutaway/plan) with locked camera views, lighting, and material palette so Blender 3D modeling is accurate from every side. Use whenever creating new reference concept art for buildings, interiors, furniture, props, or vehicles before 3D modeling.
---

# Reference Sheet Generator (Multi-Angle & Consistent)

Never model a complex 3D asset from a single ambiguous perspective sketch. Before writing Blender geometry, generate **standardized, multi-angle reference sheets** with locked camera angles, consistent countable features, and clean studio lighting so every side, depth, and interior layout is unambiguous.

## Choose the Sheet Format

### Format 1: Enterable Buildings & Multi-Room Houses (2 Paired Sheets)
Use **2 separate sheets** instead of cramming everything into 1 noisy image:
- **Sheet A — Exterior Multi-Angle (`ref_<asset>_ext.png`, 16:9 or 3:2):**
  - **2×2 grid** on a clean neutral light-grey studio background (`#DCE0E2`), zero text/labels:
    1. **Top-Left:** True orthographic **Front Elevation** (straight-on, zero perspective distortion — used for `ruler_overlay.py` & exact height/width ratios).
    2. **Top-Right:** True orthographic **Side Elevation** (showing L-wing/depth & roof pitch transition).
    3. **Bottom-Left:** **3/4 Front-Right Hero View** (showing main entrance, veranda, and side wing join).
    4. **Bottom-Right:** **3/4 Back-Left View** (showing back exit, rear roof join, and service windows — eliminates "guessed back").
- **Sheet B — Interior Layout & Cutaway (`ref_<asset>_int.png`, 16:9 or 3:2):**
  - **Conditioned visually on Sheet A** (always pass Sheet A as a reference input when generating Sheet B so wall plaster, window positions, post count, floor footprint, and door locations match 100%!).
  - **2-panel or 3-panel layout**, zero text/labels:
    1. **Left / Top:** **Isometric Dollhouse Cutaway (Roof Removed)** showing every room, partition wall, doorway, floor tile transition, and key furniture placement.
    2. **Right / Bottom:** **1–2 Eye-Level Interior Vignettes** showing hero room atmosphere, ceiling beams, window framing, and prop scale.

### Format 2: Reusable Furniture, Props, Weapons & Vehicles (1 Sheet — 4-View Turnaround)
- **Single 2×2 or 4-column Turnaround Sheet (`ref_<prop>_turnaround.png`):**
  1. **Front Orthographic** (exact width, symmetry, height fractions)
  2. **Side Orthographic** (exact depth, leg rake, backrest curve, profile thickness)
  3. **Back Orthographic** (back joinery, bracing, panel seams — no guessed back)
  4. **3/4 Hero View** (overall 3D form, bevel highlights, material finish, wear pattern)

## Strict Consistency Rules (Prompt Contract)

Every image-generation prompt MUST specify:
1. **Exact Countable Anchors:** State exact numbers so views do not contradict each other (e.g., *"exactly 6 front veranda timber posts on trapezoidal concrete umpak bases, 4 front louvered windows, 1 centered double front door, 1 side exit door on the right wall, 1 back kitchen exit door"*).
2. **Locked Studio Lighting & Background:** Flat, soft overcast daylight (no harsh dramatic cast shadows hiding silhouette edges) on a solid neutral light-grey background (`#DCE0E2`).
3. **Zero Clutter / Zero Text:** Explicitly forbid text labels, dimension arrows, watermarks, compass roses, floor-plan annotations, or people (keeps silhouettes clean for `ruler_overlay.py` and `compose_review.py`).
4. **Locked Material Palette (Grounded 1996 Rural Java default for Desa Jagad Liya):**
   - Matte weathered cream plaster (`#CFC6B4`) with subtle bottom moss/dampness
   - Aged dark walnut/teak wood (`#463020` / `#6B4A31`), matte roughness (no plastic gloss)
   - Terracotta clay `genteng` roof tiles (`#8D553A` / `#6C3E29`)
   - Mossy concrete plinth (`#5E6056`), classic muted cement `tegel` floor tiles
5. **Cross-Sheet Conditioning:** When generating Sheet B (interior) or a variant prop in the same furniture family, **always pass Sheet A (or the approved Hero Prop #1 sheet) as an image reference** so wood tone, weathering, and visual scale stay cohesive across the entire game.

## Mandatory Quality Gate Before Modeling

After generating a reference sheet, inspect it via `read_file` and verify:
- [ ] **Cross-view consistency:** Post counts, window counts, roof pitch, and L-wing orientation match across all panels.
- [ ] **Clean silhouette:** No cropped corners, no text/arrows touching the object, neutral background.
- [ ] **Copy to project repo:** Save approved sheets to `docs/concept/ref_<name>_ext.png` (and `_int.png`).
- [ ] **Ruler-First Handoff:** Immediately run `.agents/skills/blender-image-to-3d/scripts/ruler_overlay.py` on the primary orthographic view before writing any Blender `bpy` code.
