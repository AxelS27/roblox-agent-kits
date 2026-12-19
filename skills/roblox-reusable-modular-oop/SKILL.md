---
name: roblox-reusable-modular-oop
description: Modular & OOP architecture standard for reusable 3D assets (doors, windows, interior furniture, village props) and tag-driven Luau services in Roblox Studio. Guarantees exact Blender-to-Studio cutout fit, GPU instancing, and zero duplicate scripts across multi-building maps.
---

# Roblox Reusable Modular Assets & OOP Architecture

Keep the entire project clean, scalable, and Steam-grade across all buildings by enforcing strict **reusable asset libraries** and **OOP tag-driven Luau services**.

---

## 1. Reusable Asset Catalog (`ReplicatedStorage.DesaWeningTemplates`)

Never rebuild or duplicate common interactive objects inside every building's GLB. Build once at hero craft (`1024×1024` PBR), upload once, and instantiate across all buildings for Roblox GPU instancing:

| Category | Reusable Assets | Scale Standard |
| :--- | :--- | :--- |
| **Doors (`DoorsAndWindows/`)** | `Door_Double_Front_1996`, `Door_Single_Panel_1996`, `Door_Wood_Plank_1996`, `Door_Bathroom_1996` | `4.0x` (built at `1 stud = 0.28m`) |
| **Windows (`DoorsAndWindows/`)** | Standard `Krepyak` louvered windows (`5.2 × 5.8` cutout) + clear glass | `4.0x` |
| **Interior Furniture (`InteriorProps/`)** | 26 standalone 1996 props (beds, wardrobes, desks, tables, chairs, tungku, bak mandi, TV, radio, lamps, HT) | `4.5x` (built in real meters `1.0m`) |
| **Village / Exterior Props** | Utility poles, fences, lamps, benches, vegetation, barrels | Standardized per asset |

---

## 2. Exact Cutout-to-Door Snap Contract (Zero Size Mismatch)

Every Blender house recipe (`scripts/blender/pieces/*.py`) MUST use these **exact locked cutout dimensions** (in Blender studs before `4.0x` Studio import) so reusable doors & windows snap in with **0.00-stud precision**:

- **Standard Wall Thickness:** `EXT_T = 1.00`, `INT_T = 0.70–1.00` (reusable *kusen* depth `1.30` straddles both cleanly).
- **Double Front Door w/ Transom Cutout (`Door_Double_Front_1996`):** **`6.30 W × 10.00 H`** Blender studs (`7.06 W × 11.20 H` Studio studs at `4.0x`) — keeps the upper *bovenlicht* transom (`8.62–9.87`) 100% open while tucking plaster safely inside the `0.42` jambs and `9.85–10.21` top architrave.
- **Single Door Cutout (Rooms / Balcony / Side / Back / Bathroom):** **`5.10 W × 8.25 H`** Blender studs (`5.71 W × 9.24 H` Studio studs at `4.0x`) — tucks plaster `0.15` studs behind each jamb and `0.25` studs above the `8.00` inner header so zero wall ever pokes below beveled *kusen* edges.
- **Standard Window Cutout:** `5.20 W × 5.80 H` Blender studs → `5.82 W × 6.50 H` Studio studs at `4.0x`.
- **Bathroom High Ventilation Louver (*Bovenlicht*):** `2.60 W × 1.00 H` at `sill = 6.90` Blender studs (privacy height, never a low window).
- **Same Scale Rule:** Always scale both the house shell and its reusable doors/windows by the **exact same multiplier (`4.0x`)** in Studio so every *kusen* and leaf fits flush with zero gap and zero clipping.

---

## 3. OOP & Tag-Driven Luau Architecture (Zero Duplicate Scripts)

- **NEVER** put a `Script` or `LocalScript` inside every door, cabinet, drawer, chair, or light!
- Use **OOP ModuleScript classes/services** in `ServerScriptService.Services.*` and `StarterPlayerScripts.Core.*` driven by **`CollectionService` tags + Instance Attributes**:
  - **`DoorService`** (`Tag: "InteractableDoor"`): Reads `OpenAngle`, `IsLocked`, `KeyId`, `HingePivot` attributes and tweens the door leaf cleanly around its hinge origin.
  - **`LightSwitchService`** (`Tag: "InteractiveLightSwitch"`): Reads `HouseId`, `LampState` (`Normal` | `Flicker` | `Dim` | `Broken`), `IsOn`, `BaseBrightness`, and `TargetLamp` (`ObjectValue`) to toggle room lights with click SFX, erratic horror flicker loops, dead-bulb feedback, and house-wide blackout/breaker hooks.
  - **`InteriorPropService`** (`Tags: "InteractiveCabinetDoor"`, `"InteractiveDrawer"`): Opens wardrobe/bufet doors **1 by 1** (`*_door_L`, `*_door_R`) and slides hollowed drawers (`*_drawer`) exposing real shelves/keys inside.
  - **`SeatService`** (`Tag: "InteractiveSeat"`): Handles sitting/standing on reusable chairs and benches.
- **Zero-Code Placement:** Dropping a cloned template from `ReplicatedStorage.DesaWeningTemplates` into any new house automatically inherits its tag, attributes, hinge pivot, and full gameplay interactivity with **zero extra scripting**.

---

## 4. Modular Blender Python (`bpy`) Standards

- Put shared geometry, color (`hex_to_linear`), bevel material inheritance, validation (`validate_piece`), and export utilities in `scripts/blender/kit_lib.py`.
- Keep each reusable kit (`doors_1996_kit.py`, `props_interior/*.py`) and each building (`b18_rumah_darma.py`, etc.) self-contained, parameterized, and runnable **live inside active Blender** (no headless when Blender MCP is open).
