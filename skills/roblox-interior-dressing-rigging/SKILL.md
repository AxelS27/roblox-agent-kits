---
name: roblox-interior-dressing-rigging
description: Fast, consistent interior set-dressing and interactive rigging workflow for the 20+ enterable 1996 Indonesian village buildings (B01-B23) in Desa Jagad Liya using Workspace.InteriorPropsShowcase_1996, DoorService, LightSwitchService, DetailProp vs GameplayCover tagging, and CameraBookmarks. Use whenever furnishing rooms, wiring doors/switches, or populating building interiors.
---

# Interior Set-Dressing & Auto-Rigging Standard (B01–B23)

*Desa Jagad Liya* has 20+ enterable rural Javanese buildings (`MapBlockout.Buildings.B01`–`B23`). Always reuse the pre-rigged 1996 catalog instead of building bespoke furniture or ad-hoc door scripts per room.

## 1. Reusable Source Assets (Clone, Don't Rebuild)

- **Furniture & Appliances:** Clone from `Workspace.InteriorPropsShowcase_1996`. Every hero prop is already pre-rigged for:
  - `CollectionService` tag `"InteractableProp"` with `PropKind` (`HingeDoor`, `Drawer`, `HingeLid`, `LiftLid`, `LightSwitch`, `FuseBox`, `TvToggle`, `RadioToggle`, `OilLamp`, `StoveFire`) and child `PropPrompt` (`ProximityPrompt`, key `F`, `Style.Custom`).
  - `SeatService`-compatible `PropSeat` parts on chairs, benches, and dipan beds.
- **Architectural Shell & Clearances:** Maintain minimum **5 × 7.5 stud** R15 doorway clearance and unobstructed **4.5-stud** hallway/stairwell walking lanes so both players and `PathfindingService` AI (`AgentRadius <= 2.0`) never snag.

## 2. Standard Room Folder Hierarchy

Keep every dressed building structurally identical so services (`DoorService`, `LightSwitchService`, `Act1IntroService`, `HorrorDirectorService`) find nodes predictably:

```text
MapBlockout.Buildings.<BuildingId>
  Shell / Exterior           -- Static walls, roof, plafon ceiling, floor
  Doors                      -- Door_<RoomName> models wired to DoorService
  Interior                   -- Cloned furniture & decor props (tagged DetailProp / GameplayCover)
  Lighting                   -- Tungsten ceiling bulbs + LightSwitch wall switches (LightSwitchService)
  StoryNodes (optional)      -- InspectOnly clues, PhotoTarget markers, HidingSpot tags, PatrolNodes
```

## 3. Mandatory Physics, Lighting & Mobile Hygiene Per Room

1. **Ground Snap & Zero Clipping:** Compute floor `Y` via downward raycast or floor `TopSurface` `Position.Y + Size.Y * 0.5`, then seat the prop bounding-box bottom cleanly flush (`±0.02 studs`) with zero wall interpenetration.
2. **Mandatory Front-Face / Orientation Audit (NEVER Place Backwards Cabinets!):**
   - **Never guess yaw angles (`0°/90°/180°/-90°`) for wall-backed furniture** (`lemari`, `rak_dapur`, `bufet`, `meja_kerja`, `nakas`, `tungku_pawon`, `tv_tabung`, `radio`)! Imported GLB props can have different local forward axes (`±X` or `±Z`).
   - Always compute the prop's **true front direction** from its body `BasePart.CFrame` (NEVER `Model:GetBoundingBox().Rotation` — Roblox returns a world-axis-aligned `0°` box whenever `PrimaryPart == nil`, which causes `2× buildingYaw` crooked furniture!) to its interactive front child (`*_door_L_Node`, `*_drawer_L_Node`, `pawon_kayu_bakar_Node`, `tv_screen_Node`), verify **`abs(errFrom90_vs_BuildingWall) <= 0.5°`**, and run a **dual-raycast orientation audit** on every placed furniture piece before finishing:
     - **Front raycast (`faceDir * 6 studs`):** MUST hit `OPEN_ROOM` (`nil` or `Distance > 3.5 studs`) — never a wall!
     - **Back raycast (`-faceDir * 4 studs`):** MUST hit its backing wall (`Distance <= 3.0 studs`) for wall-mounted/wall-backed cabinets.
   - Always confirm visually via an interior `screen_capture` showing cabinet doors/drawers facing cleanly into the room!
3. **Fairness Tagging (`MobileOptimizer`):**
   - Tag pure clutter (plates, newspapers, wall calendars, small bottles, frames, rugs) with `CollectionService` tag `"DetailProp"` AND set `CanCollide = false`, `CanQuery = false`, `CanTouch = false`, `CastShadow = false`.
   - Tag solid cover / hiding furniture (wardrobes, beds, heavy tables) with `GameplayCover = true` and `CanCollide = true` — NEVER tag cover as `DetailProp`.
3. **Shadow-Light Budget (`Future` Lighting):**
   - At most **1 shadow-casting warm tungsten bulb (`#FFB85C`, `Shadows = true`, `Range = 16–24`)** per room; any accent/oil lamp uses `Shadows = false`.
   - Wire every room bulb to its room wall switch (`LightSwitchService`) and ensure bulb cords connect flush to the plafon ceiling (zero floating bulbs).
4. **Door & Lock Attributes (`DoorService` / `LockService`):**
   - Locked quest doors: set `KeyId` matching `KeyRegistry`.
   - One-way shortcut doors: set `IsBarredFromInside = true` + `BarredInsideSign`.
   - Afternoon NPC-occupied locked doors: set `StoryLocked = true` (handled by `WorldBarrierService`).

## 4. Reusable Auto-Snap & Hygiene Helper (`execute_luau` in `Edit`)

Wrap every room dressing pass in `ChangeHistoryService` and run this hygiene pass on `<Building>.Interior`:

```lua
local CollectionService = game:GetService("CollectionService")
local ChangeHistoryService = game:GetService("ChangeHistoryService")

local function auditAndCleanInterior(interiorFolder: Instance)
	local rec = ChangeHistoryService:TryBeginRecording("Interior hygiene pass")
	local cleaned = 0
	for _, d in ipairs(interiorFolder:GetDescendants()) do
		if d:IsA("BasePart") then
			if not d.Anchored then
				d.Anchored = true
			end
			local isDetail = CollectionService:HasTag(d, "DetailProp")
				or (d.Parent and CollectionService:HasTag(d.Parent, "DetailProp"))
			if isDetail then
				d.CanCollide = false
				d.CanQuery = false
				d.CanTouch = false
				if d.Size.Magnitude < 4 then
					d.CastShadow = false
				end
				cleaned += 1
			end
		end
	end
	if rec then ChangeHistoryService:FinishRecording(rec, Enum.FinishRecordingOperation.Commit) end
	return cleaned
end
```

## 5. Verification Before Completing a Building
1. Add an interior `CFrameValue` entry to `ServerStorage.CameraBookmarks` (e.g., `Village_B08_Interior`).
2. Capture `screen_capture` from both exterior doorway and interior 3/4 view and inspect via `read_file` for floating furniture, wall clipping, ceiling gaps, or harsh lighting.
3. Walk through every doorway and stairwell in Playtest via `character_navigation` to confirm zero invisible collisions or snags.
