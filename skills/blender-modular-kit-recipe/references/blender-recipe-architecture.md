# Blender Modular Kit Recipe Architecture & Engineering Reference

## 1. Recommended Directory Layout

```text
scripts/blender/
├── kit_lib.py              # Shared scale, hex_to_linear, add_beam, validators, bake & export
├── build_all.py            # Headless batch runner -> outputs build/manifest.json
├── pieces/                 # Individual modular piece & landmark recipes
└── buildings/              # 3-pass building assembly recipes
build/
├── meshes/                 # Exported *_high.glb / *_high.fbx and *_low.fbx
├── textures/               # Baked 1024x1024 *_color.png, *_roughness.png, *_normal.png
├── previews/               # Multi-angle verification renders
├── manifest.json           # Piece transforms, tri counts, validation status
└── asset-ids.json          # Cached Roblox Open Cloud AssetIds
```

## 2. Mandatory Pre-Build Reference Breakdown Checklist

Before writing a single `bmesh` call for an asset with a reference image, explicitly note:
1. **Proportions:** `Width : Depth : TotalHeight` (in Roblox studs, `1 stud = 0.28 m`).
2. **Vertical Bands (% of total height):** e.g., for `pos_ronda`: Base→Deck `24%`, Deck→Eave `48%`, Eave→Ridge `26%`.
3. **Countable Details:** railing slats per side, stair treads, molding steps, window bays, roof tile rows, pillar count, hanging props.
4. **What is ABSENT:** explicitly list items *not* in the reference so you don't invent clutter (e.g., no front railing, no umpak stone blocks, no X-struts).
5. **Sampled Hex Colors:** record dark, mid, light, and moss/weathering hex codes → convert every single one with `hex_to_linear()`.

## 3. Exact `sRGB -> Linear` Color Helper (`kit_lib.py`)

Blender's `Principled BSDF` inputs expect **Linear RGB**. Raw sRGB values look noticeably pale/washed out:

```python
def srgb_channel_to_linear(c: float) -> float:
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

def hex_to_linear(hex_str: str, alpha: float = 1.0) -> tuple[float, float, float, float]:
    h = hex_str.lstrip("#")
    r, g, b = (int(h[i:i+2], 16) / 255.0 for i in (0, 2, 4))
    return (srgb_channel_to_linear(r), srgb_channel_to_linear(g), srgb_channel_to_linear(b), alpha)
```

## 4. Point-to-Point Beam Helper (Prevents Reversed Braces & Overshoot)

Never guess Euler rotation signs for diagonal braces, stair stringers, rafters, truss struts, or ropes:

```python
def add_beam(bm, p1_studs, p2_studs, w_studs: float, h_studs: float, mat_index: int = 0):
    v1 = Vector(p1_studs) * STUD
    v2 = Vector(p2_studs) * STUD
    diff = v2 - v1
    length = diff.length
    if length < 1e-5:
        return
    mid = (v1 + v2) * 0.5
    rot_m = diff.normalized().to_track_quat('Z', 'Y').to_matrix()
    ret = bmesh.ops.create_cube(bm, size=1.0)
    verts = ret["verts"]
    for v in verts:
        p = Vector((v.co.x * w_studs * STUD, v.co.y * h_studs * STUD, v.co.z * length))
        v.co = (rot_m @ p) + mid
    for f in {f for v in verts for f in v.link_faces}:
        f.material_index = mat_index
```

## 5. Exact Roof Eave & Pitch Formula (Prevents Drooping Roofs & Clipping)

Always define `EAVE_Z` at the **outermost overhang edge** (`ROOF_HALF_Y`), NOT at the inner post (`POST_Y`):

```python
ROOF_HALF_Y = POST_Y + overhang_y
ROOF_RISE   = RIDGE_Z - EAVE_Z
SLOPE_TAN   = ROOF_RISE / ROOF_HALF_Y
SLOPE_ANG   = math.atan(SLOPE_TAN)

def roof_plane_z(abs_y: float) -> float:
    return RIDGE_Z - SLOPE_TAN * abs_y
```

- All internal rafters, purlins, king posts, and collar beams **must** clamp their top Z strictly below `roof_plane_z(abs_y) - half_thickness` so zero wood pokes through roof tiles.
- Short vertical stub posts at `y = ±POST_Y` cleanly bridge from `EAVE_Z` up to `roof_plane_z(POST_Y)` so the roof is visibly and physically supported from every angle.

## 6. Per-Island Outward Face-Orientation Validator

Roblox renders front faces only by default. Checking only *total* mesh volume can miss one flipped sub-box! Validate **every connected island**:

```python
def count_inverted_islands(bm) -> tuple[int, int]:
    visited = set()
    islands, inverted = 0, 0
    for f in bm.faces:
        if f in visited:
            continue
        islands += 1
        stack = [f]
        group = []
        while stack:
            cur = stack.pop()
            if cur in visited:
                continue
            visited.add(cur)
            group.append(cur)
            for e in cur.edges:
                for nf in e.link_faces:
                    if nf not in visited:
                        stack.append(nf)
        vol = 0.0
        for lf in group:
            v0 = lf.verts[0].co
            for i in range(1, len(lf.verts) - 1):
                vol += v0.dot(lf.verts[i].co.cross(lf.verts[i + 1].co)) / 6.0
        if vol < 0:
            inverted += 1
    return islands, inverted
```

## 7. Scale, GLB/FBX Export & Roblox Open Cloud Tips

- **Unit Scale:** `1 Roblox stud = 0.28 meters`. When importing `.glb` via Roblox Open Cloud, if `math.max(size.X, size.Z)` arrives in raw meters, scale once via `model:ScaleTo(1 / 0.28)` (`3.5714`).
- **Prefer `.glb` (glTF 2.0 Binary)** for Roblox Open Cloud & Import 3D: embeds baked `Color`, `Roughness`, and `Normal` PNGs so Roblox auto-creates a single `SurfaceAppearance` with all PBR maps intact.
- **Blender 5.x API note:** Use `Euler((rx, ry, rz), 'XYZ').to_matrix()`, never `Matrix.Euler`. Always `bpy.ops.object.select_all(action='DESELECT')` before Cycles baking so non-mesh objects (`Light`, `Camera`) don't raise `RuntimeError`.
- **Instancing:** Never merge a whole town into one giant mesh. Upload unique kit pieces, cache IDs in `build/asset-ids.json`, and clone/place in Roblox Studio via Luau.
