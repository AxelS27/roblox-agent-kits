---
name: roblox-multiplayer-replication-security
description: Enforce 1-4 player co-op safety, server authority, StreamingEnabled resilience, remote validation, race-condition guards, and disconnect cleanup in Roblox Studio Luau services and controllers. Use whenever creating or editing server services, RemoteEvents, shared world interactions (doors, seats, vehicles, chores, pickups, NPCs), or client replication handlers.
---

# Roblox Multiplayer Replication & Security Standard

*Desa Jagad Liya* (1996) supports **1–4 players (solo or co-op)** with **session-scoped state** (no DataStore). Every feature that works in solo playtesting MUST survive 2–4 simultaneous players, high latency, `StreamingEnabled`, and sudden disconnects.

## 1. Server Authority & Remote Validation (Zero Trust)

Every `RemoteEvent.OnServerEvent` handler MUST validate inputs before mutating state:
1. **Rate limit first:** Guard every remote using `ReplicatedStorage.Shared.RemoteRateLimiter` so spam/exploit packets are dropped cheaply.
2. **Type-check every argument:** Validate types/ranges via `ReplicatedStorage.Shared.TypeGuard` (never trust client `Instance`, `number`, `string`, or `CFrame` — check `typeof(x)`, `x == x` for NaN, `math.abs(x) < math.huge`, and ancestry like `target:IsDescendantOf(workspace)`).
3. **Distance & state checks on server:** Re-verify `(root.Position - targetPos).Magnitude <= maxReach + tolerance` on the server. Reject interactions if the player is dead, seated, in a locked cutscene, or stunned.
4. **Anti-cheat alignment:** Keep movement/speed/teleport limits consistent with `ServerScriptService.Services.AntiCheatService` and `ReplicatedStorage.Shared.GameConfig`. Never trust client-reported damage, healing, fuel, or quest completion.

## 2. Co-op Race Condition Guards

Whenever 2+ players can touch the same world object (doors, seats, motorcycle, broom/chores, item pickups, NPCs, light switches):
- **Atomic ownership / lock attribute:** Claim ownership synchronously on the server *before* any `task.wait()` or tween (`inst:SetAttribute("OccupiedBy", player.UserId)` or `inUse[inst] = player`). Check and set in the same tick without yielding between them.
- **Shared vs Per-Player state clarity:**
  - *World state* (door open/closed, key picked up, chore progress, objective stage, weather) lives on the server and replicates to all players.
  - *Personal UX* (dialogue camera, inspect overlay, HUD prompts, client-local scares) stays scoped to the interacting `Player` — never lock Player B's camera or controls when Player A inspects a note or talks to an NPC (unless it is an explicit shared story cutscene).
- **Late-joiner / respawn sync:** Replicate current world state via Attributes, `CollectionService` tags, or an initial sync snapshot on `PlayerAdded`/`CharacterAdded` — never rely solely on one-shot `FireAllClients` signals sent earlier in the session.

## 3. Disconnect & Respawn Cleanup (Mandatory)

Every service that stores per-player state, locks an object, binds a seat/vehicle, or tracks an active interaction MUST wire `Players.PlayerRemoving` (and `Humanoid.Died` where applicable):
- Release any `OccupiedBy` / seat / motorcycle / chore / dialogue lock held by the leaving player.
- Clean up per-player `Maid` connections and clear tables indexed by `player` or `player.UserId` to prevent memory leaks.
- Never let a disconnected player soft-lock a mandatory Main Quest item (e.g., if a player carrying a key or quest tool leaves, return/respawn the key at its world anchor or transfer to remaining players).

## 4. `StreamingEnabled` Resilience

In large multi-building maps (`Map1_Blockout`, `MapBlockout`), clients do NOT have all workspace instances loaded at once:
- **Never assume `workspace.MapBlockout.Buildings.B18...` exists immediately on client startup.** Use `CollectionService:GetInstanceAddedSignal(tag)` / `GetInstanceRemovedSignal(tag)` or guarded `FindFirstChild` / `WaitForChild(name, timeout)` with `nil` handling.
- **Always pair Added + Removed handlers:** When an instance streams out, clean up client-side `Maid` connections/tweens/sounds attached to it; when it streams back in, re-bind cleanly.
- **Persistent quest anchors:** Set `Model.ModelStreamingMode = Enum.ModelStreamingMode.Persistent` ONLY on essential lightweight anchor models (e.g., active quest NPCs, key vehicles) — never on heavy decorative buildings.
- **Passing Instances over Remotes:** If the server sends a `BasePart`/`Model` reference to a client outside its streaming radius, the client receives `nil`. Send stable string IDs/keys (e.g., `doorId`, `npcKey`, `buildingId`) or target `Vector3` coordinates for distant objectives/waypoints.

## 5. Pre-Ship Co-op Checklist
- [ ] Remote protected by `RemoteRateLimiter` + `TypeGuard` + server distance check?
- [ ] Atomic lock before any yield for shared interactables?
- [ ] `PlayerRemoving` + `Humanoid.Died` release all locks and clean `Maid`?
- [ ] Client code handles `nil` / stream-out without throwing errors?
- [ ] Quest items cannot be permanently lost if a player disconnects?
