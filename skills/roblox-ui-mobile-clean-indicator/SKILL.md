---
name: roblox-ui-mobile-clean-indicator
description: Build and QA box-free Monochrome Horror HUDs, modals, and cross-device (PC/Mobile/Gamepad) controls for Desa Jagad Liya (1996). Enforces the Clean Indicator Rule (MotorHintsUI / StatusRow), mutual-exclusion busy attributes, CustomFirstPerson Modal cursor unlock, PreferredInput prompts, and Studio Device Simulator verification.
---

# Clean Indicator UI & Cross-Device Mobile UX Standard

Always read [context/ui/DESIGN_SYSTEM.md](../../../context/ui/DESIGN_SYSTEM.md) and [context/ui/AGENTS.md](../../../context/ui/AGENTS.md) alongside this skill before creating or modifying any UI.

## 1. The Clean Indicator Rule (User-Mandated)

Every new HUD indicator, hint row, meter, QTE, or progress bar MUST mimic either **`MotorHintsUI`** or the flashlight battery **`StatusRow` in `EquippedItemHintsUI`**:
- **Box-free layout:** No heavy opaque cards, borders, or modal panels for gameplay HUDs.
- **Typography:** `RobotoMono` (`Enum.Font.RobotoMono`), crisp high-contrast white/off-white text with subtle `UIStroke` legibility over dark horror scenes.
- **Keycaps & Tracks:** Compact dark rounded keycap badges (`[F]`, `[SPACE]`, `[RMB]`) paired with thin rounded horizontal progress tracks (`3–4px` height, e.g., `96×3` on `CustomPrompts`).

## 2. Mutual-Exclusion "Busy" State Contract

Before showing any HUD, accepting gameplay hotkeys, or opening a modal, ALWAYS check the canonical busy flags:

```luau
local function isPlayerBusy(localPlayer: Player): boolean
	local char = localPlayer.Character
	if localPlayer:GetAttribute("PrologueCutsceneActive") or localPlayer:GetAttribute("IsGameLoading") then
		return true
	end
	if not char then
		return false
	end
	return char:GetAttribute("IsMenuOpen") == true
		or char:GetAttribute("IsInspecting") == true
		or char:GetAttribute("IsReadingNote") == true
		or char:GetAttribute("IsSweeping") == true
		or char:GetAttribute("IsInCutscene") == true
end
```

- Any new focus-stealing UI MUST set the appropriate attribute on open (`IsInspecting`, `IsMenuOpen`, or `IsInCutscene`) and **guarantee cleanup** on close, character death, and `AncestryChanged`.
- **First-Person Cursor Unlock:** Because `CustomFirstPerson` locks the mouse center, any clickable overlay (`TabMenuUI`, `InspectUI`, `DialogueUI`, `FMRadioUI`, `DeathScreen`) MUST activate a `Modal = true` button (or `MouseBehavior` override) while open and restore lock on close.

## 3. Cross-Device & Mobile-First Input Rules

- **Use `UserInputService.PreferredInput`** (`KeyboardAndMouse` | `Touch` | `Gamepad`), NOT `TouchEnabled` alone (touchscreen laptops & phones with Bluetooth controllers break `TouchEnabled` checks). Subscribe to `UserInputService:GetPropertyChangedSignal("PreferredInput")`.
- **Always honor `gameProcessedEvent`** in `UserInputService.InputBegan` so typing/UI clicks never trigger gameplay actions.
- **Zero Keyboard-Only Softlocks:** Every core action (interact `F`, crouch, flashlight, camera shutter/zoom, stand up `[SPACE]`, FM radio seek, close modal) MUST have a clean on-screen touch button or direct tap affordance when `PreferredInput == Enum.PreferredInput.Touch`.
- **No Hover-Only Interactions:** Touch has no hover; keep primary actions tappable with generous hitboxes (`>= 44×44 px` minimum touch target) spaced clear of thumbstick & system gesture safe areas (`ScreenInsets = Enum.ScreenInsets.CoreUISafeInsets`).
- **Prefer Input Action System** (`InputContext` with `Priority` + `Sink = true`, `InputAction`, `InputBinding` with `UIButton`) for brand-new control schemes.

## 4. Device Simulator Verification Gate

Before marking any UI change complete:
1. Run desktop Playtest `screen_capture` and inspect via `read_file` (verify no HUD overlap with `ObjectiveHudUI`, `CustomHotbarUI`, `EquippedItemHintsUI`, or `DialogueUI`).
2. Load Roblox Studio's built-in **`rbx-device-simulator-lua`** skill (`get_roblox_skill`) to test at least one **Phone (landscape)** and **Tablet** viewport:
   - Check text readability (never cramped or clipped off-screen).
   - Check thumb zones & safe areas (buttons never hidden behind Roblox top bar or movement thumbstick).
   - Confirm zero console errors in `get_console_output`.
