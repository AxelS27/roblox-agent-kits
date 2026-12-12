# Grid, Blockout & Destruction Specification

## 1. `docs/map-grid.json` Schema

Keep this file as the single source of truth shared between Roblox gray-box generation and Blender building assembly.

```json
{
  "mapName": "desert_town_01",
  "cellSizeStuds": 8,
  "storyHeightStuds": 14,
  "gridWidth": 40,
  "gridDepth": 32,
  "destructible": true,
  "spawns": [
    { "id": "SpawnA", "team": "A", "cells": [[2, 14], [4, 18]] },
    { "id": "SpawnB", "team": "B", "cells": [[36, 14], [38, 18]] }
  ],
  "objectives": [
    { "id": "WellSquare", "label": "Well Square", "cell": [20, 16], "radiusCells": 3 },
    { "id": "DogLeg", "label": "Dog Leg", "cell": [18, 7], "radiusCells": 2 },
    { "id": "Cistern", "label": "Underground Cistern", "cell": [22, 24], "level": -1, "radiusCells": 3 }
  ],
  "buildings": [
    {
      "id": "B01_SpiceHall",
      "role": "Spice Hall",
      "footprint": "U",
      "stories": 2,
      "enterable": true,
      "originCell": [12, 10],
      "cells": [[12,10],[13,10],[14,10],[12,11],[14,11],[12,12],[13,12],[14,12]],
      "doors": [{ "cell": [13, 12], "facing": "S", "story": 1 }]
    }
  ],
  "cover": [
    { "id": "C01", "cell": [19, 15], "height": "waist", "sizeStuds": [6, 3.8, 3] },
    { "id": "C02", "cell": [21, 17], "height": "full", "sizeStuds": [6, 7.5, 4] }
  ]
}
```

## 2. Semantic Gray-Box Color Legend

Use `Enum.Material.SmoothPlastic` and these muted colors so screenshots read clearly without distracting from layout:

| Element | Color3 (RGB) | Notes |
| :--- | :--- | :--- |
| Ground / Streets | `155, 155, 155` | Neutral mid-gray |
| Building Walls | `195, 195, 195` | Light gray |
| Roofs / Floors | `170, 170, 175` | Cool light gray |
| Cover (Waist / Full) | `135, 105, 80` | Muted brown (easy to spot in top-down view) |
| Spawn A / Spawn B | `95, 130, 175` / `175, 100, 95` | Soft blue / soft red |
| Objectives | `190, 165, 85` | Muted gold |
| Perimeter Wall | `90, 90, 95` | Dark slate |

## 3. Luau Route Timing & Sightline Audit Pattern

Run via `execute_luau` after building `Workspace/MapBlockout`:

```lua
local PathfindingService = game:GetService("PathfindingService")
local WALK_SPEED = 16

local function measureRoute(fromPos: Vector3, toPos: Vector3)
	local path = PathfindingService:CreatePath({
		AgentRadius = 2.2,
		AgentHeight = 5.5,
		AgentCanJump = true,
	})
	path:ComputeAsync(fromPos, toPos)
	if path.Status ~= Enum.PathStatus.Success then
		return nil, path.Status.Name
	end
	local waypoints = path:GetWaypoints()
	local totalDist = 0
	for i = 2, #waypoints do
		totalDist += (waypoints[i].Position - waypoints[i - 1].Position).Magnitude
	end
	return {
		studs = math.floor(totalDist + 0.5),
		seconds = math.floor((totalDist / WALK_SPEED) * 100) / 100,
		waypoints = #waypoints,
	}, "Success"
end

local function hasClearSightline(a: Vector3, b: Vector3, ignoreList: {Instance})
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = ignoreList
	local eyeOffset = Vector3.new(0, 4.5, 0)
	local result = workspace:Raycast(a + eyeOffset, (b + eyeOffset) - (a + eyeOffset), params)
	return result == nil
end
```

## 4. Box-Based Destruction Foundation

When `destructible = true`, keep the gray-box structural parts as the authoritative simulation layer even after stylized visual meshes are added later:

- **Attributes on every structural box:**
  - `StructuralId` (string, unique, e.g. `B01_S1_W04`)
  - `StructuralRole` (`"Wall" | "Column" | "Floor" | "Stair" | "Roof"`)
  - `StructuralHP` (number, e.g., Wall = 150, Column = 220, Floor = 180)
  - `SupportedBy` (comma-separated `StructuralId` list for floors/roofs above Story 1)
- **Visual Binding Rule:** Stylized visual meshes attach to their parent structural box (`StructuralId`). When `StructuralHP <= 0`:
  1. Server destroys the structural box and fires destruction visuals for all bound meshes.
  2. Server checks every remaining `Floor`/`Roof` whose `SupportedBy` references the destroyed box; if zero live supports remain, cascade collapse it.
- **Security:** Damage, HP reduction, and collapse checks run **100% on the server**.
