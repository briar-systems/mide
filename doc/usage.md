# Using mide

mide works the way desktop editors do. If you're unsure what something does, press `Ctrl+P` and type: every command is there with its key, and the key bar at the bottom shows the keys that matter where you are. Click a command on it to run it.

## Panes

The screen is a tree of panes. Each pane is a row of tabs, and any pane can show any view: documents, Files, Outline, Problems, Terminal, Output, Debugger, Settings, Extensions.

- `Alt+Arrow` goes to the pane on that side. Clicking a pane does the same.
- `Alt+\` splits right and `Alt+-` splits down. A new pane lists what it can show. Type to narrow the list and press `Enter`.
- `Alt+N` adds a view to the pane.
- `Alt+Delete` closes the tab and `Alt+Shift+Delete` the pane.
- `Alt+K` keeps a preview tab open.
- `Alt+Enter` folds a pane away and brings it back. `Alt+F` fills the screen with it.
- `Alt+Shift+Arrow` resizes the pane. You can also drag the line between two panes, or double click it to fit.
- `Ctrl+Alt+Arrow` moves the tab to the pane on that side. You can also drag a tab: drop it on another pane's tabs to join them, or near an edge to make a new pane.
- `Alt+1` to `Alt+9` pick a tab by number, and `Alt+PageUp`/`Alt+PageDown` step through them.

The rule is simple. **Alt arranges the screen. Ctrl acts on text and files. The F keys build, run and debug.**

Nothing opens by itself. A failed build or a test run reports in the status bar, and the view with the details comes to the front only if it's already on screen.

### Preview tabs

A file you only look at opens in a preview tab, its name in italics, and the next file you look at takes that tab over. That goes for a click in the file tree, going to a definition, a problem or a search result, and stopping in the debugger. Each pane has one preview tab at most.

It becomes an ordinary tab when you change or save the file (an agent's changes don't count), double click the tab or the file in the tree, press `Enter` on the file, move the tab, or press `Alt+K`. A file you name, as with `Ctrl+O`, opens in an ordinary tab from the start. Set `preview_tabs = false` under `[ui]` to have every file do so.

### Keeping an arrangement

"Layout: Keep This Arrangement for This Folder" saves the panes to the folder's `.mide.toml`, and "Layout: Keep This Arrangement as My Default" saves them for every folder. "Layout: Back to the Kept Arrangement" restores it. It's one line you can also write by hand:

```toml
[ui]
layout = "files:28 | (file / problems,terminal:12)"
```

`|` puts panes side by side and `/` stacks them. Commas list a pane's tabs. `:28` holds a pane at 28 cells, `:40%` gives it a share, and `:folded` folds it.

## Projects

"Project: Save" makes a project of what's open, one folder or several, under a name you give it. From then on mide keeps everything as it changes: panes, tabs, cursors, scroll, unsaved text, terminals and canvases. Open it again with `mide <folder>` or `mide -p <name>` and it's all where you left it, even after a crash.

The project's name is over the file tree and in the status bar, where a click opens "View: Projects". That view lists every project with its folder, which one is open here and whose folder is gone. `Enter` opens the one the list is on in this window, `R` renames it and `D` deletes it, which takes away what mide kept and leaves its folders alone. Opening another project first keeps the one that's open, and what runs in its terminals ends as it does when you quit.

"Project: Open" picks one by typing, and "Project: Rename" and "Project: Delete" are for the one that's open. In a shell, `mide projects` lists them and `mide projects --delete <name>` deletes one. `mide <folder> -n` opens one fresh without touching its saved state, unless you save over it with "Project: Save".

### Several folders

"Project: Add Folder" puts another folder beside the first, picked from the ones next to it or typed as a path, and `mide <folder> <folder>` opens several at once. "Project: Remove Folder" takes one out again and leaves it on disk. The list is kept with the project, never in a folder. Adding one to a folder that isn't a project yet makes it one. A folder can't be added inside another that's open.

The file tree has a root for each folder. `Ctrl+O` and an agent's search go through all of them, and a file is named from its folder's name, as `loom/src/ui.mach`. Two folders of one name are told apart by what's above them.

The folder you're working in is the one the document you're on, or were last on, is in. `F7`, `F6`, `F5` and the Tasks view are for that folder, and a new terminal starts there. Each folder's `.mide.toml` holds for its own files, language tools and tasks. How the window looks, its keys and its panes come from the first folder's, and so does what the Settings view shows and changes as this folder's.

An extension written before 0.19.0 knows only the first folder. One that names `mide = "0.19.0"` can follow the folder you're working in.

## Editing

| | |
|---|---|
| Open a file by name or path | `Ctrl+O` |
| New, save, save all, close, quit | `Ctrl+N`, `Ctrl+S`, `Ctrl+Alt+S`, `Ctrl+W`, `Ctrl+Q` |
| Undo, redo, cut, copy, paste | `Ctrl+Z`, `Ctrl+Y`, `Ctrl+X`, `Ctrl+C`, `Ctrl+V` |
| Find, replace, next, previous | `Ctrl+F`, `Ctrl+R`, `F3`, `Shift+F3` |
| Go to line | `Ctrl+G` |
| Select all, line, next match | `Ctrl+A`, `Ctrl+L`, `Ctrl+D` |
| Cursor above or below, back to one | `Ctrl+Up/Down`, `Esc` |
| Move a line, comment it | `Ctrl+Shift+Up/Down`, `Ctrl+/` |
| Delete a line, duplicate it | `Alt+Shift+K`, `Alt+Shift+D` |
| Word wrap | `Alt+Z` |

The mouse does what you expect: click to place the cursor, drag to select, double click a word, triple click a line, `Alt+click` for another cursor, and the wheel scrolls whatever it's over. Right click opens a menu for what's under the pointer. The find bar has buttons for its keys, those it has room for, and the status bar's items open what they name on a click.

In the file tree, `Ctrl+N` makes a file (a name ending in `/` makes a folder), `F2` renames or moves, and `Delete` deletes after asking.

## Code

With a language's extension installed:

| | |
|---|---|
| Complete, describe, go to definition, references | `Ctrl+Space`, `Ctrl+K`, `F12`, `Shift+F12` |
| Rename, format, symbols, apply fix, go back | `F2`, `Alt+Shift+F`, `Ctrl+T`, `F4`, `Ctrl+B` |
| Next and previous problem | `F8`, `Shift+F8` |
| Build, build and run, test, stop | `F7`, `Ctrl+F5`, `F6`, `Shift+F5` |
| Choose what runs | `Alt+F5` |
| Debug or continue, breakpoint | `F5`, `F9` |
| Step over, into, out | `F10`, `F11`, `Shift+F11` |

Right click a document or a pane for build, run, test, debug and Choose What Runs, and Stop while something runs.

Click the gutter to set a breakpoint. `gdb` is the debugger unless a language names another. The Debugger view has a button for each of these and for Pause.

### Tasks

What `F7` builds, `F6` tests, `Ctrl+F5` runs and `F5` debugs is a task, and a project can have any number. A language's extension makes three of its own from its tools: `build`, `run`, which needs `build`, and `test`. So a project in a standard form, as a Go module, a Cargo crate, a Python file or a Mach project, builds, runs and tests with no settings at all. Any task you write is a `[[task]]` table in any of the three settings files below:

```toml
[[task]]
name       = "server"
artifact   = "game-server"     # what the last build wrote of this name
args       = ["--port", "8080"]
dir        = ""                # the folder it starts in, the project's by default
env        = { LOG = "debug" }
needs      = ["build"]         # tasks that run first
background = true              # it runs on, and what needs it waits until it is ready
ready      = "listening"       # the text its output holds once it is ready

[[task]]
name    = "play"
program = "out/linux-x86_64/debug/bin/game"  # a path in the project
needs   = ["build", "server"]
group   = "run"                              # build, test or run: the key it is under
default = true                               # chosen in its group until you choose another
```

A task starts its `program`, its `command`, a command line, its `artifact`, the file the last build wrote for the artifact of that name, or its `tool`, the project's language's `build`, `run` or `test` as that language's settings have it. With none of them it only runs what it needs. Words can hold `{root}`, `{file}` and `{out}`, as a language's tools do, a word whose hole is empty is left out, and a word that is `{args}` alone is where the `args` go, where they otherwise follow the command.

Starting a task starts everything it `needs` first, each once, in an order that runs each after what it needs, and those with no order between them side by side. A task that fails stops the rest from starting. A `background` task is needed once its output holds its `ready` text, or as soon as it starts when it has none, and it runs on after the chain is done, for the next chain that needs it, until `Shift+F5` stops everything. `problems` names a language, as `problems = "go"`, whose build reads the task's output into the Problems view. A task whose output is records, as a build with a json report writes, runs quietly, and every other has a tab of its own in the Output view, the chosen one in the first. `F5` debugs the chosen run task when it starts a program, and runs one that starts a command line. A name that's no task, or names that lead back around, start nothing.

Tasks come from the language's tools, then what extensions offer, then each settings file in turn, and a task of a name given again replaces the one before whole. An extension for a build tool offers more, as the Mach one offers one for each program the project builds.

"View: Tasks" lists every task with its group and where it is from, beside the keys of the one the list is on. `Tab` goes between the list and the keys, which open in a box over the screen when the view is under 100 columns wide, and `Enter` changes a key in a popup made for its kind, as the Settings view does: a truth flips, a group or a tool is picked, a list or the environment is edited entry by entry. The change is one key of the `[[task]]` in the file the task is from, the rest of the file as you wrote it. A task an extension offers or the language's own is kept in this project's settings first and changed there. `R` runs the task and what it needs, `C` chooses it in its group, `N` begins one in this project's settings, `K` keeps one there, `S` moves one from there to `.mide.toml` to share it, and `D` removes one from its file, where any task it hid shows again.

"Run: Choose What Runs" (`Alt+F5`) lists the run group's tasks with where each is from, and the choice is kept with the project. It also begins a new task in this project's settings or this folder's `.mide.toml`, keeps an offered task or the language's in this project's settings to change it, and moves one from this project's settings to `.mide.toml` to share it. "Test: Choose the Tests" does the same for the test group.

## Settings

"View: Settings" (or `mide --settings`) shows every setting, color and key, searchable and grouped. `Enter` changes a value and `Delete` resets it. The same settings live in plain TOML:

- yours, in `mide/config.toml` in your config folder (`~/.config` on Linux, `~/Library/Application Support` on macOS, `%APPDATA%` on Windows)
- a project's own, kept beside its state in mide's state folder (`~/.local/state/mide` on Linux, `~/Library/Application Support/mide` on macOS, `%LOCALAPPDATA%\mide` on Windows), read over yours. It's yours alone and never in the folder
- a folder's, in `.mide.toml` at its root, read over both. It goes with the folder, to commit and share

"Changes go to" at the top of the Settings view picks which file a change is written to, and each setting says which file its value comes from. Choosing this project's settings in a folder that isn't a project yet makes it one at the first change. A setting only your own settings may set, as `[mcp] enabled`, is passed over in a folder's `.mide.toml` and allowed in a project's own.

"Settings: Open Your Settings File", "Settings: Open This Project's Settings File" and "Settings: Open This Folder's Settings File" open each as text, with every setting listed. A change in any of them applies at once, in every running editor.

```toml
[editor]
tab_width = 4
format_on_save = true

[tools]
shell = "fish"

[keys]
"alt+shift+b" = "build.build"
"f6" = ""
```

The theme starts dark, with a magenta accent. `[theme]` holds the few colors everything is drawn from, and `[interface]` lets you set any single part.

Some `Ctrl+Shift` keys only reach mide in terminals that report keys in full: kitty, foot, ghostty, wezterm, alacritty, or tmux with `extended-keys on`. Every command also has a key that works in any terminal.

## Extensions

"Extensions: Show" opens the list of installed and available extensions. Pick one and press `i` to install, `u` to update, `d` to remove. `Ctrl+U` updates everything, and `r` reads the indexes again for what is new. What there is to know of the one the list is on is beside the list, or, when the view is under 100 columns wide, in a box that `Enter` opens. The view's own commands are buttons over its list too. Each extension may start only the programs its manifest names, and you're asked before it can.

mide reads the indexes as it starts and once a day while it's open. When extensions have updates this mide can take, the status bar says how many, and a click there ("Extensions: Show Updates") lists them. Nothing is updated until you say so. With `check_updates = false` under `[extensions]` in your own settings, the indexes are read only when you ask, with `r` or by updating everything, and the status bar says nothing.

An extension can open files in a view of its own, as the hex extension does binary files. `[files] open_with` says which files open where, a file pattern to an opener's id or `text`, in any of the three settings files, each over the one before. The longest pattern that fits a file's name is chosen first, before the extensions' own patterns and the check for binary files, however the file is opened. "File: Open With..." (also on the file tree's and a tab's right-click menu) opens a file in any opener that can take it, or as text, and can keep the choice as a pattern.

```toml
[files]
open_with = {"*.bin" = "briar-systems/hex.bytes", "*.log" = "text"}
```

A program is given what mide offers it and mevl's std, except `std.file` and `std.console.read`: it reads files through `mide.file`, and whatever it prints is kept with it.

An extension may work for as long as it needs. One that takes longer than a moment goes on for a few milliseconds of each frame, so you can keep working, and what else is asked of it waits until it is done. After 5 seconds the status bar says so, as `Git has run for 6 s`, with a `Stop` button beside it. "Extensions: Stop the One Running Longest" does the same from the keyboard. Stopping ends only what it was doing, and the extension stays loaded, unless it was still loading. mide never stops one by itself. The `mide ext` commands, with no one there to stop a program that never ends, end one after 60 seconds.

An extension can also show text laid out as a page is, as the Markdown preview does, from mide 0.5.0 (api 1.2). Its view's parts are bold, italic, underlined, struck or dim, and colored as code is by class. It is told its view's width as it changes, and lays its text out there itself: `view.measure` counts the cells a text takes, `view.wrap` sets styled text in lines behind a lead such as a bullet or a quote's bar, and `view.color` colors a text as any installed language is. A view can open `beside` the document, and the `change` event with `editor.text(path)` follows a document as it is edited. Its build's reader names each output by its artifact with `outputs`, `output_name` and `output_path`, so a task can start `artifact = "name"`. From mide 0.7.0 (api 1.3) a language's extension offers tasks for the folder with `language.offer`, each shaped as a `[[task]]` is. An offered command line starts a program the manifest's `runs` lists, as its tools do. A view under 100 columns wide has no room for its detail beside its rows, and opens it in a box on `Tab`. From mide 0.15.0 (api 1.4) `view.detail` takes a `brief`, which such a view shows in the line under its rows. From mide 0.16.0 (api 1.5) it is told how wide its detail is with `detail_resized`, as `view.detail_width` gives it, so it can wrap a text there. From mide 0.23.0 (api 1.8) it is told which of its rows are on screen with `scrolled`, so it can lay its columns out for those.

An extension's `extension.toml` names the least mide it runs on, `mide = "0.3.0"`, and is given what that release gives: the `mide.*` modules as they were in it, and the mevl it embeds. One that names a newer mide than yours is refused at install and at load, saying both versions, and the Extensions view shows it as needing a newer mide rather than as installable. A manifest from before there was a `mide` key says `api` instead, and still loads: `api = 1` or `"1.0"` reads as mide 0.1.0, and `api = "1.1"` as 0.2.0.

mide is the whole toolchain for writing one, with no mevl of its own to install:

- `mide ext dev <folder>` loads it from that folder and reloads it on save.
- `mide ext check <folder>` loads it with no editor, its program compiled by the mevl mide embeds, and says what it adds.
- `mide ext compile <folder>` compiles its program as the editor loads it, `main.mevl` and every file it uses, against the `mide.*` this mide gives it and with `std.file` and `std.console.read` refused, and runs none of it. Each problem is said by its file in the folder, `lib/diff.mevl:3:7`. It is how an index checks sources it does not trust.
- `mide ext test <folder>` plays its `test/<name>.test` scripts with no editor and compares what it did with `test/<name>.out`.
- `mide ext run <file>` runs one of an extension's files with no editor, as its own unit tests, `mide ext run test/unit/all.mevl`. It is loaded exactly as the editor loads `main.mevl`: its uses are found in the extension's folder, `mide.*` is what that extension is given, and the stage `mide ext test` plays stands behind every `mide.*` it calls. Being your own tests on your own machine, it is also given `std.file` and `std.console.read`, so a suite can read its fixtures.
- `mide ext lsp` is a language server for mevl over stdin and stdout, for your editor, which knows `mide.*`.
- `mide ext api <folder>` writes the declarations of `mide.*` to a folder, for any other tool that reads them.

[mide-ext-template](https://github.com/briar-systems/mide-ext-template) is the guide.

## Not there yet

- On Windows a debugged program has no terminal of its own, and its output comes through the debugger.
- The terminal has no selection or copy of its own. Use your terminal's.
- Paste from the system clipboard comes through your terminal's paste. Copy reaches it through OSC 52.
- The debugger follows one thread, without watch expressions or conditional breakpoints.
- A program started with no terminal that asks for a password (sudo, ssh) can draw over the editor.
