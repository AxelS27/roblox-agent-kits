# Task: Roblox Intent Layer

Design and implement an Intent Layer for the Roblox game in this project. Use [Crafter Station's Intent Layer](https://github.com/crafter-station/skills/tree/main/skills/intent-layer) as a conceptual reference: study its philosophy and architecture first, but adapt the approach to a game whose implementation lives in Roblox Studio and is accessed through Roblox MCP. Do not blindly copy its scripts, directory structure, or codebase-based thresholds.

## Goal

A fresh AI agent session should be able to understand this game's purpose, major systems, and important design decisions without scanning the entire Roblox Studio project. It should read a small root map, follow only the context relevant to the user's task, and then inspect the relevant live implementation through Roblox MCP.

This is **persistent, selective project context**, not a replacement for live inspection or a transcript of previous sessions. Write all Intent Layer artifacts in English, including the root `AGENTS.md`, child contexts, and any design-system document, even when the request is in another language. User-facing conversation can follow the user's preferred language.

## Distinct responsibilities

- **Skills:** Teach the agent *how* to do Roblox development tasks, such as UI work, debugging, playtesting, networking, and safe persistent-data changes. Generic Roblox practices belong here, not in game-specific Intent documentation. Creating a skill library is not part of this initial setup.
- **Intent Layer:** Describes *this game's* stable purpose, architectural intent, responsibilities, boundaries, contracts, conventions, important decisions, and routes to deeper context. Store it as Markdown in this repository.
- **Roblox MCP:** Provides access to the *current* Roblox Studio project: DataModel, Instances, scripts, UI, properties, and, when supported, runtime output and playtesting. Use it to inspect and validate relevant implementation, not to dump the entire game into context.

Studio is the source of truth for **current implementation**. Existing code does not automatically reveal **intended design**. If implementation conflicts with documented intent, verify what changed. If intent cannot be inferred reliably, mark it as uncertain and ask the user about consequential decisions rather than inventing an explanation.

## Non-negotiable organization rule

Organize Intent Layers by **semantic system responsibility**, not by Roblox Studio container. Studio hierarchy answers *where code lives*; Intent Layer answers *how the game is organized conceptually*.

For example, a Shop system may span `StarterGui`, `StarterPlayer`, `ServerScriptService`, and `ReplicatedStorage`. Those locations belong in one Shop context if they jointly implement one system. Physical paths are navigation aids inside that context, not the structure of the documentation.

Do not put Intent documentation in Roblox Studio as Scripts, ModuleScripts, LocalScripts, StringValues, or documentation Instances. Do not create speculative systems or empty context folders to fill out a template.

## Fresh-session routing contract

The intended workflow for a future agent is:

1. Read the repository root `AGENTS.md` at session start. Confirm that the agent environment actually loads or directs agents to that file; do not assume a file is automatically discovered just because it exists.
2. Identify the semantic system(s) relevant to the user's request using the root navigation map.
3. Read **only** the linked child context(s) needed for the task. Read a dependency's context when the change crosses its contract; do not load all child contexts by default. Child files in `context/` should be explicitly linked from root or another context because nested `AGENTS.md` files may not be auto-loaded by the agent harness.
4. Inspect the **relevant current implementation** through Roblox MCP before changing it. Follow references and dependencies as needed, not every script in the game.
5. Plan, implement, and validate when this is a development task. After meaningful work, run an Intent Check: did stable architectural knowledge or a convention change? Update only the relevant context if yes.

For example, a request to build a shop UI should route from root to the UI context and, if present, the Shop context and its relevant contracts. The agent should then inspect the current theme, reusable components, representative screens, controllers, and Shop implementation through MCP before editing. It should not generate generic Roblox UI from memory or read unrelated game systems.

The root `AGENTS.md` must contain a concise version of this routing contract so it works independently of `TASK.md` in future sessions.

## Initial setup workflow

### 1. Discover the actual project

Inspect Roblox Studio using Roblox MCP **before** writing claims about the game. Start broad and cheap: important containers such as `Workspace`, `ReplicatedStorage`, `ServerScriptService`, `ServerStorage`, `StarterPlayer`, and `StarterGui`; names; scripts; remotes; UI; and likely bootstrap entry points. Then selectively read relevant scripts and follow `require()` and networking relationships when useful.

Look for actual gameplay systems, services/controllers, shared modules, configuration, persistent-data ownership, networking abstractions, reusable UI, and initialization flows. The goal is a conceptual map, not an exhaustive inventory or full source dump.

If Roblox MCP is unavailable or cannot inspect the project adequately, **do not invent the architecture or claim verification**. Report what could and could not be inspected, ask for access or an alternative source, and defer claims and deliverables that require live evidence. Do not modify gameplay code merely to make documentation possible.

### 2. Identify semantic boundaries

Group related server, client, shared, networking, UI, and asset concerns into meaningful systems by responsibility. Create a child context only when the system has nontrivial ownership, boundaries, contracts, or conventions that a fresh agent needs beyond the root summary. Small or simple systems can remain summarized in root.

Do not apply source-directory size thresholds from the reference project directly to Roblox Studio hierarchy. Avoid both a child file per Instance/container and one enormous file for the whole game.

### 3. Create or integrate the root context

Use `AGENTS.md` at repository root. First check for an existing root agent/context file and preserve useful existing instructions; integrate rather than overwrite them or create conflicting root instructions. If a competing root convention such as `CLAUDE.md` exists, inspect it and resolve the conflict deliberately rather than silently duplicating guidance.

Keep root short enough to read at every fresh session. As a practical target, aim for roughly 1-2 pages; prioritize clarity over a hard token limit. Include:

- Concise game purpose and core gameplay loop, if verified.
- High-level architecture and global invariants actually supported by evidence.
- Major semantic systems, each with a one-line responsibility and a child link when one exists.
- Task-oriented navigation, including where to go for UI, gameplay, networking, or data work when applicable.
- The fresh-session routing contract: read relevant child context on demand, inspect relevant live Studio implementation, and perform an Intent Check after meaningful changes.

Root is a **map**, not an encyclopedia. Avoid long path listings and details already explained in children.

### 4. Create only justified child contexts

Store child contexts under semantic locations such as `context/<system>/AGENTS.md`. The exact names and number of contexts must come from the discovered game, not from examples in this task.

For each child, include only what is useful and verified:

- Purpose, responsibilities, and non-responsibilities.
- Conceptual flow, important invariants, and public contracts.
- Relationships and dependencies on other systems; link instead of repeating their explanations.
- A few useful Roblox Studio paths or stable entry points for navigating current implementation.
- Conventions future agents must preserve and what to inspect live before changing this system.

Distinguish **confirmed intent**, **observed implementation/patterns**, and **uncertainty**. If a key design decision is not recoverable from code or existing documentation, ask the user instead of laundering a guess into a rule. If the implementation is inconsistent, document the inconsistency when important; do not pretend the architecture is cleaner than it is.

Keep each file compact and scan-friendly. Do not copy scripts, list every Instance, duplicate root prose, or record volatile snapshots. Paths should be useful entry points, not promises that the current hierarchy never changes.

### 5. Handle UI deliberately

If the game has meaningful UI, create `context/ui/AGENTS.md` covering its actual structure: screen/component separation, reusable components, theming, controllers, interaction conventions, responsive behavior, and networking boundaries where supported by evidence.

Create `context/ui/DESIGN_SYSTEM.md` **only** if a coherent visual language exists and documenting it would guide future work. Inspect multiple representative screens and relevant theme/components first. Capture stable visual direction, typography, colors/tokens, spacing, shapes, states, motion, and responsive patterns only where observable. Label explicit conventions, recurring patterns, and uncertain observations separately. Do not fabricate a design system from one screen.

## Ongoing maintenance rule

Intent Layer is not a changelog. Ordinary bug fixes, constant changes, minor UI positioning, local refactors, and new content using existing patterns normally do not require documentation updates.

Update the relevant context when future agents need to know about a major new or removed system, responsibility or ownership changes, public contract changes, networking or data-ownership changes, new project-wide conventions, important reusable UI standards, or major design-system changes.

At the end of meaningful implementation work, ask: **Did this change stable architectural knowledge or conventions?** If no, leave Intent Layer alone. If yes, update only the affected context and its navigation links. Recheck live implementation if documentation appears stale.

## Roblox development guardrails

Preserve the project's intentional architecture instead of introducing a preferred framework. Unless the project intentionally works otherwise, treat client input as untrusted, keep authoritative gameplay state on the server, keep UI focused on presentation and interaction, and use existing data/networking abstractions and reusable components. Avoid duplicate systems and remotes. Document relevant deviations rather than silently normalizing them.

These are review guardrails, not a license to assert that the current project already follows them.

## Deliverables for this initial setup

1. Study the referenced Intent Layer project and explain briefly what was adapted for Roblox.
2. Inspect the actual game through Roblox MCP and identify its semantic systems.
3. Create or integrate root `AGENTS.md` and only the justified child contexts, with explicit navigation links.
4. Add UI context and a design-system document only when evidence justifies them.
5. Review for unsupported claims, duplicated material, excessive detail, and broken links.
6. Validate from a fresh agent's perspective: starting with **only root**, can it determine what game this is, which system owns a task, what context to read next, and what to inspect live? After reading that child, does it know the contracts and boundaries without scanning unrelated systems?
7. In the final report, list created/updated files, the systems discovered, any uncertain or unverified claims, and whether MCP inspection was available.

Do not modify gameplay code or redesign the game during this initial documentation setup.

**Intent Layer follows how the game thinks. Roblox Studio hierarchy shows where the game lives. Roblox MCP connects the two.**
