# mide

A terminal IDE for Mach. A file tree, tabs, a build with problems, a terminal, the language server and a debugger, in one static binary of about 580 KB. Opened on a single file it is a plain text editor with none of that in the way.

```
mide            open the current folder
mide <folder>   open a folder
mide <file>     edit one file
```

## Build

```
mach dep pull .
mach build . --profile release
mach test .
```

loom is taken from a local checkout for now (`[dep.loom]` in `mach.toml` is a path), because mide needs loom's pointer input, modifier keys and field selection, which are on loom's `mide-input` branch and not yet in a release. Once they are, the path becomes a version.

The binary is `out/<target>/release/bin/mide`. It uses whatever `mach` is on `PATH` for the build, the tests and the language server, and `gdb` for the debugger. Both are settings.

## Keys

Nothing is modal and nothing is a chord sequence. Every command is in the palette (`F1`), which shows its key, and every key can be rebound.

| | |
|---|---|
| Palette, find file, go to line | `F1`, `Ctrl+P`, `Ctrl+G` |
| New, open path, save, save all, close, quit | `Ctrl+N`, `Ctrl+O`, `Ctrl+S`, `Ctrl+Alt+S`, `Ctrl+W`, `Ctrl+Q` |
| Tree, tree or editor, tabs | `Ctrl+B`, `Ctrl+E`, `Ctrl+PageUp/PageDown`, `Alt+1..9` |
| Find, replace, next, previous | `Ctrl+F`, `Ctrl+R`, `F3`, `Shift+F3` (`Alt+Enter` in the bar replaces all) |
| Undo, redo, cut, copy, paste | `Ctrl+Z`, `Ctrl+Y`, `Ctrl+X`, `Ctrl+C`, `Ctrl+V` |
| Line: delete, duplicate, move, comment | `Ctrl+Shift+K`, `Shift+Alt+Up/Down`, `Alt+Up/Down`, `Ctrl+/` |
| Select all, line, next occurrence | `Ctrl+A`, `Ctrl+L`, `Ctrl+D` |
| Add a cursor above or below, back to one | `Ctrl+Alt+Up/Down`, `Esc` |
| Build, build and run, tests, stop | `F7`, `Ctrl+F5`, `F6`, `Shift+F5` |
| Next and previous problem | `F8`, `Shift+F8` |
| Problems, terminal, debugger, hide the panel | `Ctrl+Shift+M`, `Ctrl+T`, `Ctrl+Shift+D`, `Ctrl+\` |
| Complete, describe, definition, references | `Ctrl+Space`, `Ctrl+K`, `F12`, `Shift+F12` |
| Rename, format, symbols, apply fix, go back | `F2`, `Alt+Shift+F`, `Alt+O`, `Alt+Enter`, `Alt+Left` |
| Debug or continue, breakpoint | `F5`, `F9` |
| Step over, into, out | `F10`, `F11`, `Shift+F11` |

The mouse does what it does elsewhere: click to place the cursor, drag to select, double click a word, triple click a line, `Alt+click` for another cursor, click the gutter for a breakpoint, click a tab, a tree entry, a problem or a stack frame, and the wheel scrolls whatever it is over.

## Settings

Two files in the same format, the project's read over the user's:

- `~/.config/mide/config.toml` (or under `$XDG_CONFIG_HOME`)
- `.mide.toml` in the project

The palette's "Settings: Open User Settings" and "Settings: Open Project Settings" open them, writing a file with every setting and its default commented out when there is none yet. Saving either applies it at once.

```toml
[editor]
tab_width = 4
format_on_save = true

[tools]
mach = "mach"
shell = "fish"
debugger = ["gdb", "-q", "-i", "dap", "-iex", "set inferior-tty {tty}"]

[build]
profile = "release"
args = ["--verbose"]

[keys]
"ctrl+shift+b" = "build.build"
"f6" = ""
```

`[build]` picks the target, profile and artifact the build, the run and the debugger use, and the arguments the program is run with. With none set the compiler's defaults apply, so a project needs no file at all.

`{tty}` in the debugger's command line is replaced by a terminal mide opens for the program, so a debugged program reads and writes in the Debug view like one that is simply run. An adapter that cannot be told a terminal is used without it, and what it reports of the program's output is shown instead.

## Source

Everything is under `src/`, one module a file, none over about 900 lines.

| | |
|---|---|
| `text/` | the text core, with no UI in it: `buffer` (lines), `doc` (undo, selections, change log), `edit` (every editing operation), `syntax` (token classes) |
| `editor` | the document view: draws a `Doc` and takes the pointer. Keys never reach it |
| `commands` | the command table. A row is a name, a title, default keys, a scope and a function. The key map, the palette and `[keys]` are all read from it |
| `keymap`, `config`, `paths`, `mem`, `js` | chords, settings (a table of rows too), path arithmetic, lists and bytes, JSON |
| `app` | the state everything shares, and opening, saving and closing documents |
| `shell` | one frame: layout, the tree, tabs, the bottom panel, the status bar, the popups |
| `prompt`, `files` | the one popup every question uses, and the file tree's model |
| `proc`, `rpc` | a child on pipes with a reader thread, and Content-Length JSON over one |
| `build`, `problems`, `tasks` | the compiler and its JSON report, the problems list, and what runs when |
| `pty`, `vt`, `terminal` | a pseudo terminal, a terminal emulator and the view of one |
| `lsp`, `code` | the language server's protocol, and what the editor does with it |
| `dap`, `debug` | the debug adapter's protocol, and what the editor does with it |

Adding a command is a row in `commands.TABLE` and a function. Adding a setting is a field in `config.Config` and a row in `config.rows`. Neither touches anything else.

## Not yet

- The terminal view has no selection or copy of its own.
- Paste from the system clipboard comes through the terminal's own paste. Copy reaches it through OSC 52.
- No pty outside Linux yet, so no terminal there, and a debugged program's output comes through the adapter.
- One debugged thread is followed. No watch expressions or conditional breakpoints.
