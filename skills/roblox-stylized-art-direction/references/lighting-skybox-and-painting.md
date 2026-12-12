# Lighting, Skybox & Painterly Texture Reference

## 1. `docs/art-style-spec.md` Template

```markdown
# Art Style Specification

- **Reference Concept Art:** `docs/concept/style_master.png`
- **Finish:** Strictly Matte (`Roughness: 0.88 - 1.0`, `Metalness: 0.0` for non-metals)
- **Shadow Hue (Crevices/Ambient):** Cool lavender-blue outdoors `#7D7AA8`, warm lavender indoors `#8E7699` (NEVER neutral gray/black)

## Locked Color Families
| Material | Base Hex | Allowed Sibling Hues | Accent Rule |
| :--- | :--- | :--- | :--- |
| Plaster Wall | `#F0B999` | `#F4C5A6`, `#E8A689`, `#F1B2A2`, `#F6CCA8` | Ground-floor lower band only: Turquoise `#4FA8A4` (`#3B8A88` / `#6DC0BC`) |
| Wood Trim | `#7C543E` | `#8C6148`, `#6A4633` | Subtle pale edge glaze |
| Street Stone | `#D9BEA3` | `#CFB195`, `#E3CBB2` | Dust tint near wall bases |

## Brush Stroke Rules
- **Base:** Single flat base color covering 100% of canvas.
- **Primary Strokes:** Wide flat-brush strokes leaning consistently (`+12° to +22°` up-right), feathered ends, `±6–10%` value shift max per layer.
- **Bristle Detail:** Thin randomized strand overlays along stroke vector so ends read as natural bristles.
- **Glazes:** Pale highlight glaze strictly on convex edges; warm/lavender dark glaze strictly in concave seams/cracks.
- **Forbidden:** Procedural Perlin/simplex noise, raw linear gradients, painted cast shadows, glossy specular highlights, accidental text, red blood-like splatters.
```

## 2. Programmatic Flat-Brush Stroke Schema

Store stroke recipes as structured data (JSON/Python) rendered by a deterministic brush engine:

```json
{
  "canvas": [1024, 1024],
  "baseColor": "#F0B999",
  "strokeAngleDeg": 18,
  "maxValueStep": 0.08,
  "layers": [
    { "name": "broad_washes", "count": 120, "widthPx": [45, 95], "lengthPx": [180, 420], "bristleStrands": 14, "alpha": 0.35 },
    { "name": "mid_strokes", "count": 450, "widthPx": [18, 40], "lengthPx": [80, 200], "bristleStrands": 10, "alpha": 0.28 },
    { "name": "crevice_lavender", "mask": "concave_ao", "color": "#857BA8", "alpha": 0.22 },
    { "name": "edge_glaze", "mask": "convex_edge", "color": "#FFF0DF", "alpha": 0.18 }
  ]
}
```

## 3. Roblox 6-Face Skybox Orientation Correction

Standard cubemap slicers (Blender/Photoshop/Equirectangular-to-Cube) frequently produce **sliced clouds at seams** in Roblox because Roblox's `Sky` properties map Left/Right and rotate Up/Down differently from standard OpenGL cubemaps.

When converting a standard cubemap (`+X, -X, +Y, -Y, +Z, -Z`) to Roblox `Sky`:

| Roblox `Sky` Property | Standard Cubemap Face | Rotation Fix Needed |
| :--- | :--- | :--- |
| `SkyboxFt` (Front) | `-Z` (or `+Z` depending on exporter) | `0°` |
| `SkyboxBk` (Back) | `+Z` (opposite of Front) | `0°` |
| `SkyboxLf` (Left) | **Swap with Right** (`+X` / `-X` check) | `0°` |
| `SkyboxRt` (Right) | **Swap with Left** (`-X` / `+X` check) | `0°` |
| `SkyboxUp` (Top) | `+Y` | Rotate **`90°` or `-90°` / `180°`** until horizon clouds align seamlessly |
| `SkyboxDn` (Bottom) | `-Y` | Rotate opposite of `Up` to match seams |

**Mandatory Seam Test:** Load the 6 faces into a `Sky` instance in Studio, move the camera to the highest roof, and orbit 360° + look straight up. If any cloud line breaks at a corner edge, swap `Lf`/`Rt` and rotate `Up` in `90°` increments until completely seamless.

## 4. Painterly Roblox `Lighting` Baseline (Luau)

Apply via `execute_luau` as a starting baseline, then tune against `docs/art-style-spec.md`:

```lua
local Lighting = game:GetService("Lighting")

Lighting.Technology = Enum.LightingTechnology.Future
Lighting.Brightness = 1.8 -- Slightly dimmed so bright painted walls never clip to white
Lighting.GlobalShadows = true
Lighting.Ambient = Color3.fromRGB(132, 114, 148)        -- Warm lavender indoor shade
Lighting.OutdoorAmbient = Color3.fromRGB(122, 128, 168) -- Cool lavender-blue outdoor shade
Lighting.ColorShift_Top = Color3.fromRGB(255, 238, 214)
Lighting.EnvironmentDiffuseScale = 0.65
Lighting.EnvironmentSpecularScale = 0.05 -- Suppresses plastic shine across the map
Lighting.ShadowSoftness = 0.35
```

## 5. Low-Graphics Detail Toggle Pattern (Client LocalScript)

Keep `GameplayCover` untouched while hiding `GraphicsTier == "Detail"` props on low-end mobile devices:

```lua
local CollectionService = game:GetService("CollectionService")

local function applyDetailTier(isLowGraphics: boolean)
	for _, obj in CollectionService:GetTagged("DetailProp") do
		if obj:IsA("BasePart") then
			obj.LocalTransparencyModifier = isLowGraphics and 1 or 0
			obj.CastShadow = not isLowGraphics
		end
	end
end
```
