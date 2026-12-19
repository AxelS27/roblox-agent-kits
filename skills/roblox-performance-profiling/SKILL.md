---
name: roblox-performance-profiling
description: Audit and optimize Roblox Studio FPS, dynamic lighting cost, physics/collision overhead, triangle budgets, StreamingEnabled health, and Luau memory leaks for large multi-building maps on desktop and mobile. Use before shipping new map zones, enterable buildings, weather effects, or heavy Heartbeat/RenderStepped controllers.
---

# Roblox Performance Profiling & Optimization Standard

*Desa Jagad Liya* combines `Lighting.Technology = Future`, rain/fog, dense foliage, and 20+ enterable buildings. Performance regressions creep in silently unless audited with live Studio metrics.

## 1. Hard Budgets ([docs/budgets.md](../../../docs/budgets.md))

- **Triangle Caps (High / Low LOD):** Small Prop `400 / 150`, Modular Structural `1,200 / 400`, Roof/Trim `2,500 / 800`, Hero Landmark `4,500 / 1,500`, Hero Tree `3,500 / 1,200`.
- **Shadow-Casting Lights (`Future` Lighting):** Shadow-casting `PointLight` / `SpotLight` are the #1 GPU bottleneck on mobile and mid-range GPUs.
  - Keep `Shadows = true` ONLY on key hero lights (player flashlight, 1 primary tungsten porch/room bulb per active room, vehicle headlights).
  - Set `Shadows = false` on secondary fill lights, distant road lamps (`> 60 studs`), and small indicator glows.
  - Keep light `Range` tight (`14–28 studs` indoors) so overlapping shadow frustums stay minimal.
- **Mobile Fairness:** Decorative clutter MUST be tagged `DetailProp` (culled by `StarterPlayerScripts.Core.MobileOptimizer` on low graphics) and NEVER double as hiding cover (`GameplayCover = true`).

## 2. Physics, Raycast & MeshPart Hygiene

For all static architectural props and decorative meshes:
- `Anchored = true` on every non-simulated part (unanchored stacked clutter kills physics step time).
- `CanCollide = false`, `CanTouch = false`, `CanQuery = false` on non-interactive small clutter, foliage cards, cables, cobwebs, and ceiling trims (reduces broadphase raycast & touch cost for footsteps, camera, and AI LOS).
- `CastShadow = false` on tiny sub-1-stud decals/pebbles/wires/grass cards.
- **CollisionFidelity:** Use `Box` for rectangular beams/furniture/walls and `Hull` for rounded props; avoid `PreciseConvexDecomposition` except on enterable doorways/hollow frames where players must walk inside.
- **RenderFidelity:** Set `Automatic` or `Performance` on distant background trees and small props.

## 3. Luau Script & Memory Hygiene

- **No Unthrottled Per-Frame Scans:** Never call `GetDescendants()`, `GetPartBoundsInRadius()`, or `PathfindingService:CreatePath()` every `Heartbeat`/`RenderStepped`. Throttle scans (`0.2–0.5s` accumulator) and cache tagged lists via `CollectionService:GetInstanceAddedSignal` / `GetInstanceRemovedSignal`.
- **Zero Connection Leaks:** Every runtime `RBXScriptConnection`, temporary `Instance`, and `Tween` MUST be tracked in `ReplicatedStorage.Shared.Maid` and cleaned on `PlayerRemoving` / `CharacterRemoving` / unmount.
- **No Unbounded Tables:** Never leave `player` keys in server dictionaries after `PlayerRemoving`.

## 4. Live Studio Performance Audit Script

Run this via `Roblox_Studio` MCP `execute_luau` (`datamodel_type = "Edit"` or `"Client"`) whenever adding a new building, area, or system:

```lua
local parts, meshes, unanchored, preciseCol = 0, 0, 0, 0
local lights, shadowLights, emitters, beams = 0, 0, 0, 0
local queryClutter = 0

for _, d in ipairs(workspace:GetDescendants()) do
	if d:IsA("BasePart") then
		parts += 1
		if not d.Anchored then unanchored += 1 end
		if d:IsA("MeshPart") then
			meshes += 1
			if d.CollisionFidelity == Enum.CollisionFidelity.PreciseConvexDecomposition then
				preciseCol += 1
			end
		end
		if not d.CanCollide and (d.CanQuery or d.CanTouch) and d.Size.Magnitude < 6 then
			queryClutter += 1
		end
	elseif d:IsA("Light") then
		lights += 1
		if d.Enabled and d.Shadows then shadowLights += 1 end
	elseif d:IsA("ParticleEmitter") then
		emitters += 1
	elseif d:IsA("Beam") then
		beams += 1
	end
end

return string.format(
	"Parts=%d Meshes=%d Unanchored=%d PreciseCol=%d | Lights=%d ShadowLights=%d | Emitters=%d Beams=%d | QueryableTinyNonCollide=%d",
	parts, meshes, unanchored, preciseCol, lights, shadowLights, emitters, beams, queryClutter
)
```

## 5. Escalation Thresholds
Flag and fix before shipping if:
- `ShadowLights > 35` active simultaneously in one playable zone
- `Unanchored` includes any static building/prop outside player/vehicle rigs
- `PreciseCol` grows unexpectedly on simple decorative props
- `QueryableTinyNonCollide > 300` (batch-set `CanQuery = false, CanTouch = false`)
- Client memory climbs continuously over a 60s Playtest soak (leak check)
