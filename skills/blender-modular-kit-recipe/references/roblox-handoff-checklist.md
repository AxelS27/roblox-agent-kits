# Roblox Asset Handoff & Blender QA Checklist

Consolidated from top Blender 5.x & Roblox asset-pipeline skill packs (`EL4CTEO/blender-skills`, `arjun988/blender-skills`, `majidmanzarpour/blender-game-skills`).

## 1. Units & Export Settings
- **Scale:** `1 stud ≈ 0.28 m` (`1 m ≈ 3.5714 studs`). Default R15 character ≈ `5–5.5 studs` tall.
- **glTF (`.glb`) — Primary:** Needs no scale tricks; preserves materials, hierarchy, and pivots (`export_apply=False` keeps hinge origins intact).
- **FBX — Secondary:** `Apply Scalings = FBX Unit Scale`, all other scales `1.0`, `Path Mode = Copy` + `Embed Textures`, `Add Leaf Bones = Off`, `Bake Animation = Off` unless exporting a clip (**one animation per exported file**).

## 2. MeshPart Hard Limits
- **`<= 20,000` triangles per MeshPart** (respect tighter project tier caps in `docs/budgets.md`).
- **Watertight & outward normals:** Zero non-manifold edges, zero inside-out islands, zero negative/unapplied scale, no zero-thickness sheets, no n-gons on export.
- **Single UV set:** One UV map, all UVs inside `0–1`. Check min/max island texel density (a good mean can hide a collapsed island).
- **LOD & Collision:** Roblox `RenderFidelity = Automatic` generates engine LODs, while our mobile low-graphics variants use explicit Low LODs when needed; always set `CollisionFidelity` (`Box` / `Hull` / `Default` / `PreciseConvexDecomposition`) intentionally.

## 3. `SurfaceAppearance` PBR Rules
- **No packed ORM:** Roblox expects separate maps — do NOT rely on packed ORM channels:
  - `ColorMap`: sRGB RGB (+ optional alpha).
  - `NormalMap`: **OpenGL tangent space (`+Y`, flat = `127, 127, 255`)**, Non-Color.
  - `MetalnessMap`: 8-bit grayscale, Non-Color (`MetalnessMap = ""` or omitted for pure matte non-metals).
  - `RoughnessMap`: 8-bit grayscale, Non-Color.
  - `EmissiveMaskContent`: 8-bit grayscale + `EmissiveTint` / `EmissiveStrength`.
- **Texture size guidance:** `5×5 studs → 256²`, `10×10 studs → 512²`, `20×20 studs → 1024²` (common PBR cap `1024²`; hard max `4096²`).
- **`AlphaMode`:** `Overlay` (default — alpha reveals part color), `Transparency` (cutout/blend), `TintMask` (alpha masks `Color` tint), `Opaque`.
- **Fast Diagnostic Bake First:** Run a quick `512px` / 8-sample / `margin=4` bake and inspect PNGs before committing to a full `1024²`–`2048²` bake.

## 4. Rigging, R15 & Accessories (when applicable)
- **Skinned meshes:** Freeze bones (`scale = 1`, `rotation = 0`), Root bone at `(0, 0, 0)`, **`<= 4` influences per vertex**, **no weights on Root**, symmetric weights.
- **Orientation:** Facing `+Z`, up `+Y` in Roblox (`-Y` forward, `+Z` up in Blender).
- **Rigid accessories & layered clothing:** `<= 4,000` tris max, texture `<= 1024²`. Layered clothing requires unmodified template `<Name>_InnerCage` + `<Name>_OuterCage`.

## 5. Fast Hard-Surface & QA Diagnostics
- **Boolean slivers / missing cuts:** Intersect decisively, avoid tangent faces, verify winding, use `EXACT` or `MANIFOLD` solver (avoid `FLOAT` on coplanar faces).
- **Bevel vanishes near a notch:** Shortest neighboring edge hit clamp-overlap — move the cut, simplify the corner, or reduce bevel radius.
- **Shading gradient on a flat panel:** Check smooth faces, sharp edges, Weighted Normal, and triangulation diagonals; split non-planar n-gons deliberately.
- **Curved silhouette segment count:** For projected radius `r` px at gameplay size, radial error is `r * (1 - cos(pi / n))` — pick cylinder/bevel segments by delivery pixel error.
