---
name: roblox-modern-luau-studio-mcp
description: Modern type-safe Luau (2026), Roblox Engine deprecation guards, field-tested Camera/VFX/Tween traps, safe Studio MCP editing (ChangeHistoryService undo, Creator Store backdoor checks), and routing to Roblox Studio's built-in rbx-* MCP skills. Use whenever writing, refactoring, or reviewing any Luau script or running bulk Studio MCP operations.
---

# Modern Luau, Engine Traps & Studio MCP Playbook

Distilled for *Desa Jagad Liya* (1996) from modern Roblox Engine standards (`EL4CTEO/roblox-skills`, `TabooHarmony/roblox-brain`, and Roblox's built-in MCP skills), excluding DataStore/monetization patterns that conflict with this project's session-scoped horror design.

## 1. Modern Luau Defaults & Deprecation Guard

Apply to every new or refactored Luau script:
- Use `--!strict` on new `ModuleScript`s and type public APIs; narrow `Instance` types via `:IsA(...)` or `FindFirstChildWhichIsA(...)`.
- Fetch services via `game:GetService("Name")` at file top (never `game.Players` or `game.Workspace`).
- Use `task.wait`, `task.spawn`, `task.defer`, `task.delay`, `task.cancel` (never `wait`/`spawn`/`delay`).
- Use `os.clock()` for intervals/cooldowns and `workspace:GetServerTimeNow()` for synced server-client timing (never `tick()`).
- Always set properties **before** setting `.Parent` (`Instance.new("Part")`, configure, then `part.Parent = ...`).
- Use `table.freeze`, generalized iteration (`for k, v in tbl do`), `if cond then a else b`, compound assignment (`+=`), and `math.lerp`/`math.clamp`/`math.round`.
- Reuse `RaycastParams` and `OverlapParams` outside loops; use `buffer` + `UnreliableRemoteEvent` for high-frequency replication.
- Write event handlers safe for **Deferred** `SignalBehavior` (never assume listener side-effects ran synchronously right after `:Fire()`).

| Avoid (Deprecated / Unsafe) | Use Instead |
| :--- | :--- |
| `wait()`, `spawn()`, `delay()` | `task.wait()`, `task.spawn()`, `task.delay()` |
| `Humanoid:LoadAnimation()` | `Animator:LoadAnimation()` |
| `Model:SetPrimaryPartCFrame()` | `Model:PivotTo()` / `Model:GetPivot()` |
| `workspace:FindPartOnRay()` | `workspace:Raycast(origin, dir, params)` |
| `BodyVelocity` / `BodyGyro` / `BodyPosition` | `LinearVelocity` / `AlignOrientation` / `AlignPosition` |
| `CFrame.new(pos, lookAt)` | `CFrame.lookAt(pos, lookAt, up?)` |
| `GuiObject.Draggable` | `UIDragDetector` |
| `player:LoadCharacter()` | `player:LoadCharacterAsync()` |
| `Camera` directly in `ViewportFrame` | `ViewportCamera` (replicates cleanly in Team Create) |

## 2. Field-Measured Roblox Engine Traps (Avoid Every Time)

- **Camera Wall-Clip Trap:** PopperCam ignores `CanCollide = false` meshes AND invisible collision proxies (`Transparency > 0.95` or total transparency `>= 0.25`). For hiding spots/vehicle shells, ghost locally with `LocalTransparencyModifier` instead of disabling collision.
- **Camera Rotational Shake Drift:** Applying rotational kick/head-bob directly onto default `camera.CFrame` causes drift (default camera reads its own CFrame back). Remove kick at `BindToRenderStep(..., Camera - 2)` and re-apply at `Camera + 3`.
- **Cutscene Camera Snap-Back:** Bind cutscene overrides at `Enum.RenderPriority.Last` and disable first-person controllers (`CustomFirstPerson`) via busy attributes for the shot.
- **Fast Subject (Motorcycle) Camera Lag:** Lead follow target by `AssemblyLinearVelocity * dt` or track an anchored proxy at `Camera - 1`, never a tumbling `Head`.
- **Tween `Completed` Cancellation Bug:** A new tween on the same property fires `Completed` with `Enum.PlaybackState.Cancelled`. Always check `if state == Enum.PlaybackState.Completed` before advancing cutscenes or destroying targets.
- **ParticleEmitter Mobile Cap:** Desktop max `400/s`, **mobile max `100/s`** per emitter. Never crank `Rate` past 100 expecting phones to look denser — use larger/longer particles or a second emitter.
- **`Highlight` 255-Slot & Spike Trap:** Disabled `Highlight`s still count toward the 255 limit, and creating/destroying them triggers geometry rebuild spikes. Hide via transparency properties and reuse; never set `Adornee` to a `Folder` (renders nothing silently — use `Model` or `BasePart`).
- **Low-FPS Spring Explosion:** Clamp `dt = math.min(dt, 0.1)` and substep spring math so unfocused Studio or 30 FPS phones never blow up procedural motion.

## 3. Safe Roblox Studio MCP Habits

1. **Undoable Bulk Edits (`ChangeHistoryService`):** Wrap non-trivial `execute_luau` mutations in `Edit` mode with `ChangeHistoryService:TryBeginRecording("Short description")` and `ChangeHistoryService:FinishRecording(rec, Enum.FinishRecordingOperation.Commit)` so the user can `Ctrl+Z` cleanly.
2. **Creator Store Backdoor Check:** Whenever using `insert_asset` from the Creator Store, immediately inspect descendants (`search_game_tree`) for unexpected `Script`/`LocalScript`/`ModuleScript` instances and remove unauthorized scripts.
3. **Never Trust `Edit` Cache vs Live `ServerMain`:** Changes made in `Server`/`Client` Play mode are discarded when Play stops — always persist fixes in `Edit` mode.

## 4. Built-In Roblox Studio MCP Skills (`get_roblox_skill`)

Call `Roblox_Studio` MCP `get_roblox_skill` whenever a task needs live engine tooling:
- `rbx-docs-search` — verify current Engine API signatures/deprecations before guessing
- `rbx-device-simulator-lua` — verify UI & touch controls across phone/tablet aspect ratios
- `rbx-network-simulator` — simulate 3G/4G lag & packet loss for co-op & `AntiCheatService`
- `rbx-perf-profiling` / `rbx-scene-analysis` — capture real MicroProfiler & `SceneAnalysisService` budgets
- `rbx-debug` — runtime breakpoints & thread inspection beyond `print()`
- `rbx-unit-test` — run Luau unit tests on `ModuleScript`s inside Studio
