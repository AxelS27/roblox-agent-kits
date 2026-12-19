---
name: roblox-item-tool-onboarding
description: Complete 6-point SOP for adding any new inventory Tool, world pickup, key, consumable, or 3D inspectable clue in Desa Jagad Liya (1996). Enforces ItemTemplates + WorldItemTemplates parity, GameConfig co-op drop policies, HolsterService offsets, universal front-facing TARGET_RADIUS=0.65 viewport framing, and EquippedItemHintsUI Clean Indicator compliance.
---

# Item, Tool & 3D Clue Onboarding SOP

Adding a new item (e.g., *Lentera Pusaka*, *Minyak Tanah*, *Kunci Makam*, *Kliping Koran*) in *Desa Jagad Liya* requires **6 coordinated steps** so pickups, dropping, co-op disconnect safety, holstering, hotbar thumbnails, and 3D inspection all work identically without glitches.

## 1. Template Parity (`ReplicatedStorage`)

1. **`ReplicatedStorage.ItemTemplates.<ItemName>` (`Tool`):**
   - Must contain a `Handle` (`BasePart` or `MeshPart`) with clean `Grip` CFrame aligned to an R15 `RightHand`.
   - Keep `CanCollide = false`, `Massless = true` on all handle/sub-parts so equipping never shifts player center of mass or triggers `AntiCheatService`.
2. **`ReplicatedStorage.WorldItemTemplates.<ItemName>` (`Model`):**
   - Required for **every** droppable or 3D-inspectable item (only non-droppable paper notes like `Note01_Kliping1978` may omit it).
   - Set a clear `PrimaryPart` and orient the visual **front face along `-Z`** so the universal viewport camera (at `+Z` looking toward `-Z`) shows the hero face cleanly.

## 2. Co-op Item Policy (`ReplicatedStorage.Shared.GameConfig.Items`)

Register `<ItemName>` under the exact 1–4 player co-op policy in `GameConfig.Items.GetPolicy(itemName)`:

| Category | Flags | Examples |
| :--- | :--- | :--- |
| **Personal Gear** | `CanDrop = false, SharedPickup = true, KeepOnDeath = true` | `Flashlight`, `Camera35mm`, `HTRadio`, `Note01_Kliping1978` |
| **Shared Chore Tool** | `CanDrop = true, SharedPickup = true` | `SapuLidi` (world pickup stays so all teammates can grab one) |
| **Unique Quest / Key Item** | `CanDrop = true, SharedPickup = false, DropOnDisconnect = true` | `GubukKey`, `FuelCan`, `Axe`, `Screwdriver`, `LenteraPusaka` |
| **Tradeable Consumable** | `CanDrop = true, SharedPickup = false` | `Bandage`, `ReviveKit` |

> **Softlock Rule:** Every unique story progression item MUST have `DropOnDisconnect = true` so `InventoryService` auto-drops it if the carrier disconnects.

## 3. Key Registry (If Key Item)

Add key metadata (`KeyId`, `DisplayName`, `ItemName`) in `ReplicatedStorage.Shared.KeyRegistry` and verify matching `KeyId` attributes on the target `DoorService`/`LockService` doors.

## 4. Universal Front-Facing Viewport Framing (`TARGET_RADIUS = 0.65`)

`InspectController`, `HotbarController`, and `TabMenuController` all share the **universal normalized framing** (`TARGET_RADIUS = 0.65`, `-Z` facing `+Z` camera, trig FOV distance):
- Test the item thumbnail inside **all 3 views** (`CustomHotbarUI`, `TabMenuUI` Backpack + detail preview, and `InspectUI` 3D viewer) in Play mode.
- If the item sits sideways or backward, rotate the template's internal geometry or set `InspectYawDeg` / `InspectPitchDeg` attributes — never hack `InspectController` for one item.
- For **world-only non-pickup clues**, set `InspectOnly = true` on the world prompt/model. Remember `InspectController` is **100% mouse-driven** (LMB drag rotate, scroll zoom, mouse-click `Tutup` / `Pick Up`, zero keyboard shortcuts) and blocks opening while `DialogueClient.IsPlaying()`.

## 5. Visible Holstering (`HolsterService`)

Register the item's R15 waist/back attachment slot and offset CFrame in `ServerScriptService.Services.HolsterService` so unequipped Backpack tools hang cleanly on `Character.HolsteredGear` without clipping the torso, and disappear automatically when equipped or dropped.

## 6. Equipped HUD & Clean Indicator Rule (`EquippedItemHintsUI`)

- Add context hints (e.g., `[F] Nyalakan`, `[LMB] Pakai`, `[Backspace] Jatuhkan` — omitted automatically when `CanDrop = false`) to `EquippedItemHintsController`.
- If the item has a resource meter (battery, film, kerosene fuel), render it inside `EquippedItemHintsUI.StatusRow` matching [context/ui/DESIGN_SYSTEM.md](../../../context/ui/DESIGN_SYSTEM.md) §0 (box-free `RobotoMono`, dark keycap badges, thin rounded track).

## 7. Mandatory Visual Verification
Capture Play-mode `screen_capture` showing:
1. Item held in first-person right hand (no viewmodel clipping or head shadow glitch).
2. Item thumbnail in `CustomHotbarUI` and `InspectUI` (front-facing, properly scaled).
3. Item holstered on waist/back when unequipped (inspect from 3rd-person or NPC/camera offset).
