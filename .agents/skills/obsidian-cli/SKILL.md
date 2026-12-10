---
name: obsidian-cli
description: Interact with Obsidian vaults using the Obsidian CLI to read, create, search, and manage notes, tasks, properties, and more. Export PDFs via `obsidian command id=workspace:export-pdf` (pixel-perfect, uses Obsidian's Chromium renderer). Run arbitrary commands and JavaScript in the app context. Also supports plugin and theme development. Use when the user asks to interact with their Obsidian vault, manage notes, search vault content, export PDFs, perform vault operations from the command line, or develop and debug Obsidian plugins and themes.
---

# Obsidian CLI

Use the `obsidian` CLI to interact with a running Obsidian instance. Requires Obsidian to be open.

## Command reference

Run `obsidian help` to see all available commands. This is always up to date. Full docs: https://help.obsidian.md/cli

## Syntax

**Parameters** take a value with `=`. Quote values with spaces:

```bash
obsidian create name="My Note" content="Hello world"
```

**Flags** are boolean switches with no value:

```bash
obsidian create name="My Note" silent overwrite
```

For multiline content use `\n` for newline and `\t` for tab.

## File targeting

Many commands accept `file` or `path` to target a file. Without either, the active file is used.

- `file=<name>` — resolves like a wikilink (name only, no path or extension needed)
- `path=<path>` — exact path from vault root, e.g. `folder/note.md`

## Vault targeting

Commands target the most recently focused vault by default. Use `vault=<name>` as the first parameter to target a specific vault:

```bash
obsidian vault="My Vault" search query="test"
```

## Common patterns

```bash
obsidian read file="My Note"
obsidian create name="New Note" content="# Hello" template="Template" silent
obsidian append file="My Note" content="New line"
obsidian search query="search term" limit=10
obsidian daily:read
obsidian daily:append content="- [ ] New task"
obsidian property:set name="status" value="done" file="My Note"
obsidian tasks daily todo
obsidian tags sort=count counts
obsidian backlinks file="My Note"
```

Use `--copy` on any command to copy output to clipboard. Use `silent` to prevent files from opening. Use `total` on list commands to get a count.

## PDF Export

Obsidian CLI has **no built-in PDF export command**, but you can trigger the native Obsidian PDF exporter (Chromium-based, pixel-perfect, identical to what the user sees in reading view):

```bash
obsidian command id=workspace:export-pdf
```

This opens a **Save dialog** — the user must click Save. There is no way to bypass the dialog with the CLI alone. Do not attempt pandoc, WeasyPrint, or other external PDF engines for Obsidian notes — they use different renderers and the output will NOT match what the user sees in Obsidian. Use `workspace:export-pdf` and tell the user to click Save.

To export a specific file, open it first:

```bash
obsidian open path="folder/note.md"
obsidian command id=workspace:export-pdf
```

## Executing commands and JavaScript

### Run any Obsidian command by ID

```bash
obsidian command id=<command-id>
```

Use `obsidian commands` to list all available command IDs.

### Run JavaScript in the app context

```bash
obsidian eval code="app.vault.getFiles().length"
```

The eval sandbox has access to `app`, `require('electron').remote`, and `require('electron').ipcRenderer`. Use this to automate tasks or inspect internal state. Always wrap async code in `(async () => { ... })().catch(e => 'ERR: ' + e.message)`.

## Plugin development

### Develop/test cycle

After making code changes to a plugin or theme, follow this workflow:

1. **Reload** the plugin to pick up changes:
   ```bash
   obsidian plugin:reload id=my-plugin
   ```
2. **Check for errors** — if errors appear, fix and repeat from step 1:
   ```bash
   obsidian dev:errors
   ```
3. **Verify visually** with a screenshot or DOM inspection:
   ```bash
   obsidian dev:screenshot path=screenshot.png
   obsidian dev:dom selector=".workspace-leaf" text
   ```
4. **Check console output** for warnings or unexpected logs:
   ```bash
   obsidian dev:console level=error
   ```

### Additional developer commands

Run JavaScript in the app context:

```bash
obsidian eval code="app.vault.getFiles().length"
```

Inspect CSS values:

```bash
obsidian dev:css selector=".workspace-leaf" prop=background-color
```

Toggle mobile emulation:

```bash
obsidian dev:mobile on
```

Run `obsidian help` to see additional developer commands including CDP and debugger controls.
