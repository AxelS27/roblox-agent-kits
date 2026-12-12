---
name: roblox-intent-layer
description: Set up or maintain a game-specific Intent Layer for a Roblox Studio project using Roblox MCP. Use when asked to create, audit, or update AGENTS.md context so fresh agent sessions can navigate the game without scanning everything.
---

# Roblox Intent Layer

Read [references/setup.md](references/setup.md) before starting. It is the canonical specification for architecture, discovery, documentation, maintenance, and validation. Follow it rather than generating generic AGENTS.md templates. Write all generated and updated Intent Layer documentation in English, regardless of the user's conversation language. This includes the root `AGENTS.md`, child contexts, and design-system documentation; communicate with the user in their preferred language unless asked otherwise.

## Invocation

Use from the repository root where the Intent Layer should live:

- `/skill:roblox-intent-layer` - assess current state and set up or maintain the layer.
- `/skill:roblox-intent-layer audit` - review existing layers against live Studio and report or fix stale, unsupported, or excessive context.

Treat any arguments as the user's requested scope. If none are provided, check whether a root Intent Layer already exists: perform initial setup if absent; otherwise audit and propose only justified updates. Do not overwrite existing agent instructions or create duplicate roots.

## Workflow

1. Read `references/setup.md`, then inspect root `AGENTS.md`, any existing context files, and project instructions. Use the **current working directory** as the target project, not this skill's directory.
2. Check that Roblox MCP can actually inspect the intended Studio project. If it cannot, report the blocker and what access is needed; do not fabricate architecture or claim setup is complete.
3. For initial setup, inspect the game broadly first, then follow only relevant entry points and dependencies. Derive semantic systems from evidence, not Roblox containers or example names.
4. Create or update a short root `AGENTS.md` and only justified child contexts. Give root an explicit read-on-demand routing rule because child context files may not load automatically from the project root.
5. Check links, supported claims, and fresh-session task routing. Report files changed, inspected systems, gaps or uncertainty, and validation status.

For maintenance or audit, use the same evidence standard, but avoid rewriting stable context when ordinary implementation changes do not affect intent. Do not modify gameplay code during Intent Layer setup.
