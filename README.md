# mide

A terminal IDE. Panes that hold any view (files, documents, an outline, problems, terminals, program output, the debugger, settings), in one static binary of about 1.5 MB. By itself it is a text editor with a file tree and a terminal. What it knows of a language, its coloring, its language server, its build, run, test, format and debug, comes from extensions, small programs in [mevl](https://github.com/briar-systems/mevl), and so does anything else that is not for every person, as the git panel is. Opened on a single file it is a plain text editor with none of that in the way.

```
mide            an empty document
mide <file>     edit a file, the tree put away
mide <folder>   open a folder with its tree, where it was left off when it is a project
```

## Build

```
mach dep pull .
mach build . --profile release
mach test .
```

loom is taken from a local checkout for now (`[dep.loom]` in `mach.toml` is a path), because mide needs loom's pointer input, modifier keys and field selection, which are on loom's `mide-input` branch and not yet in a release. Once they are, the path becomes a version.

The binary is `out/<target>/release/bin/mide`. The tools a language uses are named by its extension and found on `PATH`, each a setting, and `gdb` is the debugger unless `[tools] debugger` or a language says another.

## Panes

The screen is a tree of panes, each a stack of tabs, and any pane holds any view. Splitting makes an empty pane that lists what it can show, under headings: the documents open, the one being worked on first, with opening a file and a new file, then the views (Files, Outline, Problems, Terminal, Output, Debugger, Settings, Extensions, and Runs while an agent's runs are on screen), then the panels extensions fill. Each row has a note of what it is and the key of the command that shows it. Typing goes straight to the pane's search, which narrows the list by the palette's fuzzy match, best first. Enter takes the first match, or the row the arrow keys moved to, and Esc clears the search. A click anywhere in a pane gives it the keyboard. A view asked for from the palette opens where its kind docks (Files and Outline at the left, Settings beside the documents, the rest along the bottom) when it is not already on screen, and from there it goes wherever it is moved. A terminal is a new shell each time. The other views are one each, so picking one that is already shown moves it.

Nothing but asking for a view puts one on screen. A run, the tests, a build that fails and a debug session bring Problems, Output or the Debugger to the front of their pane when they are there, and open nothing when they are not. What is going on shows at the left of the status bar instead: building, running, debugging, or paused at a stop, and what a program exited with. `ui.views_open_themselves = true` has those views open for them instead.

Under the status bar a key bar names the keys that matter where the keyboard is: a document, a list, the find bar, a terminal, an empty pane, a prompt, and the stepping keys while a debugged program is stopped. It reads the keys from the bindings, so a key bound anew shows as it is. `ui.key_bar = false` takes it away.

Enter or a press on a symbol in the Outline puts the cursor there and leaves the keyboard in the Outline, to go on to another. The Outline follows the cursor (`ui.outline_follows_cursor`, on unless turned off): the symbol the cursor is in is drawn in the accent (`interface.outline_here`) whichever pane has the keyboard, and its row is kept in view.

A press of the right button opens a menu of what can be done with what it is on: a tab, an entry of the file tree, a place or a selection in a document, or the pane itself. It first does what a left press would, so the menu is about the thing under the pointer, and every row is a command that also has a name in the palette and, where it has one, a key shown beside it.

A pane that closes gives its room to one pane beside it, the one after it in its row before the one before, and every other pane keeps its size. A pane held at a size, as the file tree is, is never the one that grows while another can. A tab moved away leaves its pane open and empty.

Drag a rule or a header to resize, double click a rule to fit it, double click a pane's row of tabs past the tabs to fold the pane away, click a folded pane to open it, middle click a tab or double click the shown one to close it. A file opens where documents were last used.

A rule that is fit goes where the pane beside it shows all it holds and no more: the file tree its widest open row, the outline and the problems their longest, a document its longest line. The pane that fits is the one held at a size, else the one on the left, and the one on the right when the left has no width of its own, as a terminal has none.

### Keeping an arrangement

"Layout: Keep This Arrangement for This Folder" writes the panes as they are to the folder's `.mide.toml`, and "as My Default" to your own settings, for every folder that keeps none. A folder opens that way from then on, and "Layout: Back to the Kept Arrangement" returns to it. Nothing is kept unasked, so a one-off rearrangement does not stick.

What is kept is the panes, their sizes and their views, not which files were open. It is one line, `ui.layout`, and can be written by hand:

```toml
[ui]
layout = "files:28 | (file / problems,terminal:12)"
```

A pane is the names of its views with commas between: `file` is where documents open, then `files`, `outline`, `problems`, `terminal`, `output`, `debug`, `settings`, and `empty`. A `*` goes before the view that is shown when it is not the first. `|` is between panes side by side and `/` between panes stacked, with brackets around a group cut the other way. After a pane or a group, `:28` holds it at 28 cells (never more than half the room there is), `:40%` gives it that share of its row, and `:folded` folds it away. Panes with no size share alike. A line that cannot be read is said so in the status bar and the built-in arrangement is used.

Going back to the kept arrangement closes nothing: documents go to the `file` pane, a running terminal takes a `terminal` place, and what has no place goes where it would open.

## Projects

A folder can be made a project, and a project opens where it was left off. "Project: Save This Folder as a Project" in the palette asks a name, the folder's own unless another is typed, and from then on what the editor holds is kept as it changes, two seconds after the last change and as it quits, so a crash loses only the last moment. `mide .` in the folder, or `mide -p <name>` from anywhere, opens it as it was:

- the panes, their sizes, which are folded and which has the keyboard, and each pane's tabs in order with the one shown
- each file's cursors, selections and scroll. A file that is shorter now has its cursors brought inside it, and a file that is gone is left out and named in the status bar
- unsaved text, which comes back unsaved. If the file changed on disk since, the editor asks which to keep, and undo takes back what it put in
- each terminal as a new shell in the folder its own was in, with the title its program gave it
- each canvas with what was drawn on it, and the program of one started by `mide canvas -- <command>` run again in its folder
- the folders open in the file tree, and the searches and filters of the Settings and Extensions views

A project quits without asking about unsaved text, since that text is kept. `mide . -n` (`--new`) opens the folder fresh and leaves its state for next time. `mide projects` lists the projects with their folders, and "Project: Delete" or `mide projects --delete <name>` makes the folder a plain one again, its state deleted. A folder that is not a project opens as it always has, with its kept arrangement.

The state is this machine's, as it holds its paths and unsaved text, so it is kept in the state folder and never beside the settings: `$XDG_STATE_HOME/mide`, `~/.local/state/mide` when that is not set, and `%LOCALAPPDATA%\mide` on Windows. `projects.toml` there names each project's folder and the file under `projects/` its state is in, both TOML that can be read. Two editors on one project each keep it as they go, and the one that quits last is what it opens to.

## Keys

Nothing is modal and nothing is a chord sequence. Every command is in the palette (`Ctrl+P`, and `F1` from a terminal too), which shows its key, and every key can be rebound. Opening a file has a box of its own (`Ctrl+O`): the folder's files, found by a few letters of a name. Whatever is typed is offered as a path on a row of its own, which opens a file outside the folder (`~` is the home folder) and begins one that does not exist yet.

The keys follow one rule. **Alt arranges the screen**, Ctrl acts on text and files, and the function keys build, run and debug.

| Alt | |
|---|---|
| Go to the pane on a side | `Alt+Arrow` |
| Move the pane's right or lower edge, so one arrow grows it and the other shrinks it | `Alt+Shift+Arrow` |
| Move the tab into the pane on a side. No pane is made, closed or resized for it: split first, then move | `Ctrl+Alt+Arrow` |
| Move the tab one place left or right among its pane's tabs | `Alt+Shift+PageUp`, `Alt+Shift+PageDown` (or with `Ctrl+Shift`) |
| Split right, split down | `Alt+\`, `Alt+-` |
| Fold the pane away, or open it again. The keyboard stays on it, and going to a folded pane leaves it folded | `Alt+Enter` |
| Lay the pane over the whole screen, or put it back. Going to another pane puts it back too | `Alt+F`, `Alt+Shift+Enter` |
| Add a view to the pane | `Alt+N`, `Alt+Insert`, `Alt+=` |
| Close the tab, close the pane | `Alt+Delete`, `Alt+Shift+Delete` |
| Tab by number, next, previous | `Alt+1..9`, `Alt+PageDown`, `Alt+PageUp` |

The file tree makes, renames, moves and deletes what its selection is on. `Ctrl+N` asks for a name in the selected folder, or the folder the selected file is in: a name with slashes makes the folders on the way, and one that ends in a slash makes a folder. `F2` asks for the path again, so a new name renames and a new folder moves, and the open tabs and breakpoints of a file go with it. `Delete` asks first and deletes for good, a folder with everything in it. A tab on a deleted file closes unless it holds unsaved text.

A chord can start one command in one place and another elsewhere: `F2` renames a file in the tree and a symbol in a document. Where two commands share a chord, the one for the narrower place runs there. A chord named in a settings file runs that one command and no other.

A file something else changes is read again as it changes: a build that formats, a checkout, another editor. The cursors stay near where they were and undo takes the change back. A document with unsaved changes of its own is left alone and the status bar says so, saving it then asks before it writes over the file, and "File: Read Again From Disk" takes the disk's side.

`Alt+Z` turns word wrap on or off, which is `word_wrap` under `[editor]` in your settings. A line too long for its view is drawn on more rows, cut after a blank where there is one, and the rows after its first are set in by the line's indent. The arrows, the page keys and the wheel go by rows then. Home and End stay those of the whole line.

The file tree follows its folders the same way: a file or folder that something else makes, renames or removes shows in the tree without a command, and a folder that was open stays open. The system tells the editor of each change, so nothing is read until something changed. What the system cannot tell of, as in a folder mounted from another machine, is looked at every few seconds, and "View: Reread the File Tree" looks at everything at once.

No key jumps to a view by name. A view is reached by going to its pane with `Alt+Arrow`, and one not on screen is shown from the palette (`View: Files` and the rest), where a key can be bound to it.

A terminal takes every key but the ones that arrange panes: Alt with an arrow, Enter, Insert, Delete, a digit, PageUp, PageDown, `\`, `-`, `=`, `F` or `N`, and the function keys. Alt with any other letter and `Alt+Backspace` reach the shell.

| | |
|---|---|
| Palette: every command | `Ctrl+P`, `F1` |
| Open a file by name or path | `Ctrl+O` |
| Go to line | `Ctrl+G` |
| New, save, save all, close tab, quit | `Ctrl+N`, `Ctrl+S`, `Ctrl+Alt+S`, `Ctrl+W`, `Ctrl+Q` |
| In the file tree: new file here, rename or move, delete | `Ctrl+N`, `F2`, `Delete` |
| Find, replace, next, previous, replace all | `Ctrl+F`, `Ctrl+R`, `F3`, `Shift+F3`, `Alt+Shift+R` |
| Undo, redo, cut, copy, paste | `Ctrl+Z`, `Ctrl+Y`, `Ctrl+X`, `Ctrl+C`, `Ctrl+V` |
| Line: delete, duplicate, move, comment | `Alt+Shift+K`, `Alt+Shift+D`, `Ctrl+Shift+Up/Down`, `Ctrl+/` |
| Delete a word left, right | `Alt+Backspace`, `Ctrl+Delete` |
| Select all, line, next occurrence | `Ctrl+A`, `Ctrl+L`, `Ctrl+D` |
| Add a cursor above or below, back to one | `Ctrl+Up/Down`, `Esc` |
| Build, build and run, tests, stop | `F7`, `Ctrl+F5`, `F6`, `Shift+F5` |
| Next and previous problem | `F8`, `Shift+F8` |
| Complete, describe, definition, references | `Ctrl+Space`, `Ctrl+K`, `F12`, `Shift+F12` |
| Rename, format, symbols, apply fix, go back | `F2`, `Alt+Shift+F`, `Ctrl+T`, `F4`, `Ctrl+B` |
| Debug or continue, breakpoint | `F5`, `F9` |
| Step over, into, out | `F10`, `F11`, `Shift+F11` |

Every command's first key is one that every terminal sends, and a test holds the command table to it. A terminal of the old kind sends `Ctrl+Shift+P` as `Ctrl+P`, and has nothing for `Ctrl+.` or `Ctrl+Backspace`, so none of those is the only way to anything. Four commands that other editors put on `Ctrl+Shift+letter` have `Alt+Shift+letter` as that first key for now: Replace All, Format, Delete Line and Duplicate (`R`, `F`, `K`, `D`). Any of them is changed in the Settings view. The `Ctrl+Shift` chords are bound as well (`Ctrl+Shift+P`, `R`, `F`, `O`, `K`, `D`, `Z`, and `Ctrl+.`, `Ctrl+Backspace`), and work in a terminal that reports keys in full: kitty, foot, ghostty, wezterm, alacritty, or tmux with `extended-keys on`.

The mouse does what it does elsewhere: click to place the cursor, drag to select, double click a word, triple click a line, `Alt+click` for another cursor, click the gutter for a breakpoint, click a tab, a tree entry, a problem, a symbol or a stack frame, and the wheel scrolls whatever it is over. A tab is dragged along a row of tabs to the place between two tabs it is let go at, in its own pane or another, and the place is shown as it is dragged. Dropped on another pane's middle it joins that pane's tabs at the end, and dropped near an edge it takes that half as a pane of its own. The rule between two panes, and the header of a lower one, drag to resize.

A document taller than its pane has a scroll bar at its right edge (`ui.scrollbar`, on unless turned off). Its thumb is the part in view, a press on the track brings that place to the middle of the view, and the thumb drags to scroll. The track marks errors and warnings in their colors, the find bar's matches (`interface.scrollbar_match`) and the cursor's line, the most severe where several fall on one cell.

The file being worked on is drawn in the accent in the file tree (`ui.mark_open_file`), and the tree's row goes to it when it changes, the folders above it opened (`ui.tree_follows_file`, on unless turned off). The row moves at no other time, so the tree is still yours to go about in.

## Settings

Two files in the same format, the project's read over the user's:

- `mide/config.toml` in the host's config folder: `$XDG_CONFIG_HOME` when it is set, otherwise `~/.config` on Linux, `~/Library/Application Support` on macOS and `%APPDATA%` on Windows
- `.mide.toml` in the project

### The Settings view

`View: Settings` in the palette, or `mide --settings`, opens every setting and every command's keys in a tab beside the documents. The categories are at the left, each with how many of its rows the search leaves: All, Editor, Interface, Theme, Syntax, Files, Run and Tools, Extensions, MCP, Keys, and one for each extension with settings, named by its id. `Tab` and `Shift+Tab` go from one to the next, and a click picks one. A category is the setting's own, not its table's, so `[editor]`'s on-save settings are under Files and `[interface]`'s parts under Theme. Typing searches the category shown, or every one under All, and `Esc` clears the search. `Enter` or a click on a value changes it, and `Delete` puts it back to its default.

A yes or no flips where it is. Every other kind opens a popup over the view, all of them one widget: the setting's name, what it does, where its value is from (`default`, `yours` or `folder`) with a Reset button and `Ctrl+R`, the popup made for its kind, and a key bar under it naming every key the popup takes, each a button. `Enter` saves and `Esc` cancels.

- A number shows its range. The arrows step it by one and `PageUp` and `PageDown` by ten, held to the range, and what is typed is checked as it is typed, with why it is not taken.
- A text is typed, checked the same way.
- A choice is a list of its values, each with a line about it, the one set marked. The arrows, a click, or typing the first letters of one picks it. A value set in a file that is none of them is said as the file is read, and the file keeps it as it was written.
- A list is edited entry by entry: `A` adds after the selected one, `E` edits it, `Delete` removes it and `Alt+Up` and `Alt+Down` move it. Each entry is checked by the setting's rule as it is typed, and refused with the reason: an index is a git repository at `https://<host>/<path>`, a dev folder an absolute path or `account=path`, and neither is named twice.
- A color is picked from the theme's own colors, the terminal's own color and its 16 named ones, and the 256 palette, or typed as `#` and three or six hex digits, its swatch shown as the digits come. The arrows or the mouse choose, and the interface takes the color on as it is tried. What it was and its default are shown side by side. Code only shows behind the popup when a document is on screen too, so move the Settings tab to a pane of its own (`Ctrl+Alt+Right`) to watch the syntax colors, the selection or the line numbers change. A style (the syntax classes and the line numbers) has `Tab` to switch between its text and its background, `B`, `D`, `I`, `U`, `R` or a click for bold, dim, italic, underline and reverse, and a line of code drawn in it.
- A command's keys take a pressed chord, added to the ones the command has. A chord another command has is named with every command it runs, and `Enter` takes it from them. `Backspace` alone leaves the command with no key.

The first row says which of the two files changes go to, and `Enter` on it switches. Each value is marked `yours` or `folder` for the file it comes from, so a change in your file that a folder's file overrides does not look like nothing happened. A setting read only as mide starts (`ui.mouse`, `tools.lsp`) says so.

Colors are in two tables. `[theme]` is the handful the whole interface is drawn from: the background, the text, the accent, the bars. `[interface]` is each part on its own: the pane headers, a tab that is not shown, the shown tab with the keyboard and without, the rules between panes, the selected row of a list with the keyboard and without, the parts of the status bar, the key bar, the popups, the open file in the tree, a view's heading, a document's scroll bar, and the marks of errors, warnings and notes. A part follows the theme until it is set, so changing the accent changes every part that uses it, and one part given a color of its own keeps it. `Delete` on a part sends it back to following.

The look mide starts with is a dark one, for a terminal with a dark background. Its grays are six of the 256 palette's ramp: 232 for text over a hue, 233 for the bars, 235 for what is lifted off the page (popups, a selection, a selected row without the keyboard), 238 for rules and box lines, 242 for quiet text (comments, punctuation, line numbers, what a key does) and 246 for text on the bars. The one accent is magenta and it means here: the tab and the heading with the keyboard, the selected row, the open file, and a keyword. A hue that means something is one of the terminal's sixteen, so it is that terminal's own: green for running and strings, yellow for a warning and numbers, red for an error, bright red for what the compiler acts on, bright blue for a note. On a light terminal set `[theme]` to suit, since the grays are not the terminal's. A terminal with only sixteen colors is given the two grays it has in their place, and blue behind a selection and a popup.

A change is one line of the file, rewritten where it stands, with every other line left as it was written. A file open in a tab is changed through the tab and saved. So the view and a hand edit are the same thing, and either can follow the other.

### The files

The palette's "Settings: Open Your Settings File" and "Settings: Open This Folder's Settings File" open them as text, writing a file with every setting and its default commented out when there is none yet. Saving either applies it at once, and so does a change to either from outside the editor, so several editors that are running stay as one on what the files say.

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
"alt+shift+b" = "build.build"
"f6" = ""
```

`[build]` picks the target, profile and artifact the build, the run and the debugger use, and the arguments the program is run with. With none set the compiler's defaults apply, so a project needs no file at all.

`{tty}` in the debugger's command line is replaced by a terminal mide opens for the program, so a debugged program reads and writes in the Output view like one that is simply run. An adapter that cannot be told a terminal is used without it, and what it reports of the program's output is shown instead.

## Agents

An agent can drive a running mide while you watch it: press its keys, use its pointer, and read its screen. mide speaks the [model context protocol](https://modelcontextprotocol.io) for it, and it is off until you turn it on.

```toml
[mcp]
enabled = true
```

"MCP: Turn On or Off" in the palette writes that line for you, and takes effect at once, dropping whoever is connected when it turns off. Every editor that is running follows your settings as their files change, this one among them, so the line turns it on or off in all of them. It is only read from your own settings: a folder's `.mide.toml` that names it is passed over and said so, since a folder you opened is not to decide who drives your editor. The status bar says `mcp on` while it is, and how many agents are connected while any is.

An agent's client starts `mide mcp` as its server, which is the same binary. For Claude Code that is `claude mcp add --scope user mide -- mide mcp`, or without `--scope user` for the one project. It carries each call to an editor and its answer back, and holds nothing else, so editors can come and go while it runs.

The first tools are the editor's own hands. They act on the pane you are in, as your keyboard does, and whatever you can do with the keyboard and the mouse an agent can do with them.

| Hands | |
|---|---|
| `screen` | the screen as text, with its size and the cursor, and with `styles` how each run of it is drawn |
| `keys` | press chords in order, as `ctrl+p` or `alt+left` |
| `type` | type text a character at a time, as a keyboard would |
| `paste` | put text in exactly as it is |
| `mouse` | click, double click, drag or scroll at a cell |
| `wait` | wait for the screen to show some text or to lose it, for the build or the program that is running to end, or for a time |
| `instances` | the editors that are running with MCP on |

Input is fed a chord a frame, and a call is answered once the frames it caused have run and the screen is still, so an agent neither guesses how long to wait nor reads a screen half way to another. What comes later, as a build's end or a shell's output, is what `wait` is for. Calls that change the editor are taken one at a time, whoever sent them, and a `wait` holds nothing up, so one agent can watch while another works.

The rest read what the screen is drawn from, and act on it by name.

| By name | |
|---|---|
| `state` | the panes with their places and tabs, each file tab's cursors and selections, the documents with their versions, what is building or running, and the box that is open and waiting |
| `commands` | every command: its name, what it does, its keys, and whether it applies where the keyboard is |
| `run` | run a command by its name, exactly as its key would, and say what the status bar then says and what box it opened |
| `open` | show a file to you, at a line when one is given |
| `read` | a document's lines as the editor has them, a file's from disk when it is not open, or what a view holds: a terminal's lines with what scrolled away, the output of the last build or run, the problems |
| `replace` | change a document by replacing text found in it exactly |
| `edit` | change a document at a line and a column |
| `save` | write a document to its file |
| `problems` | the errors and warnings, a line each |
| `code` | ask the language server what a name is, where it is declared, where it is used, or what a file declares, with nothing shown to you |
| `cursor` | put its own cursor in a document, or select text with it |
| `user` | where you are, what you have selected or the line you are on, and with `wait` the same when you next move |
| `canvas` | make a pane of its own to draw in, and draw: text, fills, pixels, whole rectangles of cells, and read them back |
| `canvas_input` | what you typed and clicked in a canvas, and with `wait` the next thing you do there |
| `files` | the files of the folder, all of them or the ones a pattern names |
| `search` | the lines of the folder's files that hold some text, open documents searched as the editor holds them |
| `write` | give a file the whole of its text, making it when there is none |
| `shell` | run a command line, answer with what it wrote and its exit code, and leave a long one running to be asked about |

A pane and a document are each named by a number no other is given after it, so a name an agent read means the same thing later or nothing. A document's version rises with every change to its text, and a change that names the version it was read at is refused when the text has moved on. An agent's change is one step that one undo takes back, shows as it is made, moves your cursors only to keep them on the text they were on, and reaches the language server whether the document is shown or not. A file it changes that is not open is opened in a tab, so what it touched is there to see. Lines and columns count from 1, as the status bar counts them.

An agent has a cursor of its own beside yours. It is a block in `interface.agent`, a blue to start with, and what it has selected keeps its own colors over `theme.agent_selection`, a dark blue to start with, in every pane that shows the document. It keeps to its text as the document changes, whoever changes it, and a change the agent makes leaves it at the end of the change. It never moves your cursor, and it goes when the agent does.

A change an agent makes never moves what you are looking at. Your cursor keeps to its text, and the view keeps showing the lines it showed, as it does for a change made in another pane.

"Agent: Follow the Agent, or Stop" has your view go where an agent's cursor goes: its document is scrolled to it in a pane that shows it, or shown where documents open, with the keyboard left in the pane it is in and your own cursor where it was. The status bar says `following` while it is on. Following ends when you move or type in a document, so nothing you type goes somewhere you were taken to. The other way round is `user` with `wait`, which answers an agent when you next move, select, type or go to another pane, so it can follow you as you work. What an agent changes by name does not count as you moving.

With those an agent needs no tools of its own. It finds files and text with `files` and `search`, changes them with `replace`, `write` and `edit`, and runs what it must with `shell`, and all of it happens in the editor where you see it: a file it reads has its cursor in it, a change is a step you can undo and is unsaved until it saves it, and a command runs in a view named Runs with its output kept whole for the agent. While you follow an agent, a file it reads is opened so that you see it. To hold an agent to the editor, start it with its own file and shell tools off and tell it to work in mide. For Claude Code that is `claude --disallowedTools "Read,Edit,Write,Glob,Grep,Bash"`.

A search and a listing are taken a few milliseconds a frame, so a large folder never holds the editor up, and they skip what the file finder skips.

A canvas is a pane an agent draws in for you to look at: a diagram, a table, a plan, a board it keeps up to date, a picture that moves. It is a grid of cells, each a character with its colors, counted from 0, 0 at the top left, and each cell is also two pixels, one over the other, so a canvas of 80 by 24 cells is a screen of 80 by 48 pixels in full color. What is drawn past the edge of its pane is kept, up to 512 by 256 cells.

Everything about one is said in JSON messages, a line each, with no meaning in any control byte:

| Message | Does |
|---|---|
| `{"text":"two\nlines","at":[2,1],"fg":"#ff00ff","bold":true}` | writes text, each new line under the first |
| `{"fill":[x,y,w,h],"bg":"#202020","ch":"."}` | makes a rectangle of cells the same |
| `{"px":"<base64 RGB>","at":[x,y],"size":[w,h]}` | sets pixels, three bytes each |
| `{"cells":{"at":[x,y],"size":[w,h],"text":"...","fg":"...","bg":"...","attrs":"..."}}` | sets a rectangle of cells whole, any of the four |
| `{"read":[x,y,w,h]}` | answers with those cells, at most 16384, as the `cells` message that would draw them |
| `{"clear":true}`, `{"title":"..."}` | empties it, names its tab |

What you do in one comes back as messages too: `{"text":"abc"}`, `{"key":"enter"}`, `{"paste":"..."}`, `{"press":"left","at":[12,3]}`, `{"release":...}`, `{"drag":...}`, `{"wheel":"up","at":[12,3]}` and `{"size":[80,24]}`.

The same messages go three ways. The `canvas` tool takes a list of them and `canvas_input` gives back what you did. A command run by `shell` with a canvas named draws by printing them, and gets its canvas's size and then what you do there on its input, so a program an agent writes animates with no call for each frame. And `mide canvas 3` joins any program to canvas 3 of a running editor: the messages on its input are drawn, and what the canvas answers and what you do there come out. `mide canvas new` joins it to one made for it. A program that never reads its input holds nothing up: one run by `shell` is told how many messages it missed when it reads again, and one joined by `mide canvas` is hung up on once a megabyte is waiting for it.

You start one yourself from any terminal: `mide canvas -- python3 clock.py` makes a canvas and has the editor run the command as its program, in the directory you typed it in and with that shell's environment, and `mide canvas 3 -- python3 clock.py` gives it canvas 3. The command is the editor's from then on: what it writes that is no message is in the Runs view, and it ends with its canvas.

A canvas has one program at a time, the command or the client that draws on it, and its tab says how that stands: `▸` before its name while the program runs, `■` once it has ended, which the status bar says as it happens. A program ends when its canvas is closed, when another is given the canvas, when you end it, and when MCP is turned off. "Canvas: Run Its Program Again", in the palette and on the tab's menu with "Canvas: End Its Program", starts a command the editor ran over again as it was first started, whether it is running or not, and with MCP on or off. A program joined by `mide canvas` with no command is not the editor's to run again.

A canvas opens beside the terminal unless something names a pane, takes the keyboard from nobody (in the pane you are at work in it is a tab behind yours), and is a tab like any other: you move it, fold it and close it, and it lasts until it is closed, whether or not the agent that made it is still there. What you type and click in one is kept for the agent to ask for, so what it draws can be something you work, and every command of the editor keeps its key there. A kept arrangement does not name canvases, and going back to one leaves them open.

With several editors running, a call goes to the one whose folder holds the folder the agent works in, or to the only one, and `instance` names one outright.

Each editor listens on a socket of its own, in `$XDG_RUNTIME_DIR/mide` (or `run` in the state folder named under Projects, as `~/.local/state/mide/run`), which only you can read, with a card beside it that says which folder it has open. An agent in a terminal pane has a shell, as you have.

## Extensions

An extension is a folder in `extensions/<account>/<name>/` beside the settings file with an `extension.toml` and a `main.mevl`, and its id is `account/name`, as `briar-systems/lua`. [mide-ext-template](https://github.com/briar-systems/mide-ext-template) is where one starts, and [its README](https://github.com/briar-systems/mide-ext-template#readme) is the guide to writing one. `src/ext/api/` declares everything a program can use.

The api is `1.1`. An extension says the least it needs in its manifest, `api = "1.1"`, and one that says `1.0` is not given what came in `1.1`: `mide.file` is not found, and anything else of it is refused with a message naming the manifest line that would allow it. What came in `1.1`:

- Rows of colored parts, `parts: [{text, tone}]`, with the tones `lane1` to `lane8` for a graph's lanes and the badges `ref`, `head`, `tag` and `remote`, drawn as filled labels in the theme's `lane1`..`lane8` and `badge_*` parts.
- Columns, `columns: [{name, width, align}]` with a width of cells or `"fill"`, under a header of their names. A row gives `cells`, each a text or parts, and what does not fit is cut short with `…`. `view.columns(name, columns)` changes them while it runs.
- Rows on demand: `count` and `fill(from, n)`, called for the rows on screen alone and kept until `view.changed` or `view.count` says they are not what they were, with `view.select_at(name, index, stop)` to go to a row, and a stop of it, and scroll it into view. A 200 MB file opens in a hex view in the time one screen of rows takes.
- `moved(id, stop)` as the cursor comes to rest, and `cursor: "part"` for a cursor that moves among the parts of a row that are stops, `Left` and `Right` a stop, `Home` and `End` to a row's ends, `Ctrl+Home` and `Ctrl+End` to the first row and the last. Stops are counted from 1 across the row in the order it is drawn.
- `side: "main"` opens a view as a tab where documents open, and `view.detail(name, rows, buttons, detail_columns)` fills the area beside its rows, or under them below 100 columns, its rows of cells set in columns of its own, whose header is on a line just over the first of them, as a table set among the detail's text. `Tab` or a press takes the keyboard there, with its own `detail_pick` and `detail_moved`. A button names the key its command is on and is greyed with the reason it gives in `off`.
- A heading with an id folds the rows under it on `Enter` or a press on its arrow, and `folded: true` is how it starts.
- `editor.opener{name, binary, patterns, open}` opens files in views of the extension's own. A file a person opens goes to the opener whose pattern fits its name, a longer pattern before a shorter and the first added on a tie, then to one that takes binary files when it holds a NUL in its first 8 KiB, and else opens as text. `open(path, view, asked)` is handed a new view, `<opener>.<n>`, already a tab, and a file open in one already goes to it. `editor.open(path, 0, 0, opener)` opens a file in a view of the opener it names, whatever would be chosen. An open that fails, or gives back without `view.add` of that view, closes it and opens the file as text, and says why. `File: Open as Text` does that for the view with the keyboard. The event `closed` says a view's tab closed.
- `file.read(path, from, n)`, its bytes as a text, fewer at the end of the file, `""` past it and `nil` when it cannot be read, and `file.size(path)`.
- `editor.page{language}` colors a page by a language's id, as `"diff"`. A command whose `at` is a page's name applies while that page has the keyboard, and `editor.line()` reads its cursor.
- `editor.copy(text)` puts text on the clipboard, and `editor.ask(title, start, then, true)` asks for lines in a tab of their own, handed on when it is saved, and the tab that had the keyboard has it again once they are saved or closed.
- `process.spec{env}` sets variables over the editor's own for a program.
- A `choice` kind of setting, `choices: [setting.choice{name, about}]`, picked from a list in the Settings view.
- A command's `at` is looked for by name as the command is used, so a command may be added before the view, the opener or the page it is at. `mide ext check` and the Extensions view's detail say what each command is at once the program has run, `view`, `opener` or `page or later view`, so a mistyped name shows as one the author does not know, with no warning on a page's command.
- `view.focused()` names the extension's view with the keyboard, which is the view a command at a view or an opener, or a detail's button, runs in.
- `view.state(name, text)` keeps a text for a view with its project's state, and the view's `restore` is handed it once each time the project opens where it was left off, however often the view is added.

Extensions are installed from indexes, git repositories of pins named by `[extensions] registries`, which starts as `https://github.com/briar-systems/mide-ext`. A pin names an extension's own repository, the commit a release tag of it named, and the hash of its files. The indexes are read in the background as the editor starts, and an extension is fetched from its own repository at that commit, checked against the hash and the programs the pin says it may start, and only then installed. What is installed is kept in `extensions.lock` beside the settings, and a settings folder with a lock installs the same pins where they are missing, from a cache when it has them. A pin installs that way with no question only when someone on this machine agreed to it and every program it may start. The others are asked about once, together, as a lock that came with someone else's settings is no yes of yours. What was agreed to is kept in `approved.toml` in `mide` in the host's cache folder (`$XDG_CACHE_HOME` when set, otherwise `~/.cache`, `~/Library/Caches` or `%LOCALAPPDATA%`), which does not travel with the settings, and so is the cache of fetched indexes and sources.

`Extensions: Show` opens the Extensions view as a tab where documents open, and so does choosing Extensions in an empty pane. It is one list of every extension, installed or in an index, sorted by name, with the picked one's detail beside it, or under it in a pane narrower than 100 columns. `Tab` moves between the filters All, Installed, Updates, Available and Dev, each with its count, and `/` searches ids, names and what each says it does. The header says how each index's last read went: how long ago, still reading, or why it failed. Nothing waits on a read.

The list's STATE column says what to know before pressing anything: `v0.1.1 → 0.1.2` for an update, `asks: starts <program>` for an update that would start a program the extension does not now, `did not load` in red, `dev <path>` for a dev extension, `from a repository` for one installed by its url, and the index's name for one from an index other than the first. The detail says where the extension loads from, the pin installed and whether a dev folder has set it aside, its source, index pin and api, the programs it may start and whether this machine agreed to them, what it adds, and what it said last, which is where one that did not load says why.

What the picked extension can do is on buttons in the detail, each with its key, and a button that does not apply is greyed with the reason under it. What applies to the whole list is on the key bar:

| | |
|---|---|
| `i` | install it, after a question naming the programs it may start |
| `u` | bring it to the pin its index has |
| `d` | remove it, when the editor installed it |
| `s` | open the Settings view on its settings |
| `o` | open a terminal in its folder |
| `x` | on a dev extension, stop loading it from its folder, as `mide ext dev --remove` does |
| `ctrl+u` | bring every extension the editor installed to the pin its index has |
| `r` | read the indexes again |
| `a` | add a repository: install an extension from its repository's default branch with no index, pinned to the commit it was fetched at |
| `n` | add a dev extension: a folder to load from, as `mide ext dev <path>` adds |

An update that would start a program the extension does not now asks first. `Extensions: Bring Up to Date` does what `ctrl+u` does from anywhere, `Extensions: Load Again` loads them all again, and one whose files change is loaded again by itself.

An extension starts only the programs its manifest lists, each with its words given one by one and never through a shell. A setting that names a program is read only from your own settings file, never a folder's. A program of an extension runs for two seconds as it loads and a quarter of a second each time it is called, and is cut off past that.

`mide ext dev <path>` loads the extension in a folder you work in, or each in a folder of them, from where it is, in place of an installed one of its id, and it is watched there and loaded again on save. It goes in `[extensions] dev` in your settings, and a running editor takes it up at once. Its account is the one its clone's git origin names, so a clone of `mide-ext-lua` is `briar-systems/lua`, or `local` with no origin, and `--as <account>` names another. The installed copy stays as it is, and indexes never update or write over a dev folder. `mide ext dev --remove <path>` gives the installed copy back, and `mide ext dev` lists the folders and the extensions each holds.

`mide ext test <folder>` runs an extension's tests with no editor and nothing run. Each `test/<name>.test` is a script of steps (run a command, open or save a file with its text, change a setting, choose a row, answer what it asked, let time pass, scroll a view filled on demand, move its cursor to a row and a stop, fold a heading, pick a detail row, press a button, write the lines asked for, put a page's cursor) and fixtures for the programs it starts, the files it reads and what its views kept, which give their output and status in place of running them. A program's `out` or `err` line is the rest of the line and a line's end, or one quoted word written exactly, with `\0`, `\xNN` and `\n` among its escapes, as a `file` fixture's bytes can be. What the extension did (rows, pages, messages, the settings it read, the command lines it started) is set against `test/<name>.out`, and `--write` writes it there. `src/ext/trial.mach` documents the script.

The default index has the languages (Mach, mevl, C, C++, C#, Go, Java, Rust, Zig, Python, JavaScript, TypeScript, Ruby, PHP, Lua, shell, fish, and the formats: TOML, JSON, YAML, Markdown, HTML, CSS, SQL, make, INI, Dockerfile, diff, gitignore) and git, a panel of what changed with stage, unstage, discard, commit, branches, push and pull.

## Source

Everything is under `src/`, one module a file, a folder for each part.

| | |
|---|---|
| `base/` | `mem` (lists and bytes), `paths`, `js` (JSON), `b64`, `store` (the heap an extension's program lives in), `peek` (part of a file, its size, and whether it is binary) |
| `sys/` | `proc` (a child on pipes), `rpc` (Content-Length JSON over one), `pty`, `watch` (files and folders changing) |
| `text/` | the text core, with no UI in it: `buffer` (lines), `doc` (undo, selections, change log, what a server named), `edit` (every editing operation), `syntax` (the scanner a language's coloring is data for), `wrap`, `diff` |
| `term/` | `vt` (a terminal emulator), `terminal` (the view of one), `tape` |
| `core/` | `app` (the state everything shares), `commands` and `keymap` (the command table, read by the key map, the palette and `[keys]`), `config` and `setfile` (settings as a table of rows), `panels` (views of rows an extension fills), `openers` (which extension opens a file), `calls` (the queue of calls into extensions' programs), `docs`, `disk`, `files`, `filing`, `editing`, `tasks` (what runs when) |
| `lang/` | `language` (the table of languages), `tools` (a tool's command line and how its output is read for problems), `servers`, `lsp` and `code` (language servers), `dap` and `debug`, `build`, `problems`, `shape` (formatting) |
| `ui/` | `shell` (one frame), `panes` (the tree of splits and tabs), `views`, `editor` (the document view), `layout`, `fit`, `menu`, `hints`, `prompt`, `search`, `settings`, `colors`, `arrange`, `canvas`, `panel` (an extension's view), and the parts it shares with the Extensions view: `columns`, `aside` (a list and its detail), `buttons` |
| `ext/` | `host` and `load` (an extension and its program), `manifest`, `manage` (the list, loading again, the registry), `run` (the frame's turn), and one file for each module a program uses: `speak` (language), `tune` (setting), `act` (command, menu), `show` (view), `hear` (event), `spawn` (process), `desk` (editor), `file` (file). `api/` holds their declarations. Those reach the editor only through `host.Editor`, which `live` is for the editor that runs and `stage` plays for `mide ext test`, whose scripts `trial` reads. `tool` is `mide ext` |
| `mcp/` | what agents reach the editor by: `link`, `agent`, `ask`, `tools`, `hands`, `sight`, `acts`, `hunt`, `runs`, `paint`, `bridge` |
| `bin/` | `main` |

Adding a command is a row in the command table and a function. Adding a setting is a field in `config.Config` and a row in `config.rows` naming its category, which the file, the loader and the Settings view all read. Its kind picks its popup in the view. Adding a kind of view is a row in `app.VIEWS` and its drawing function in `shell.DRAW`. Adding a module for extensions is a declaration in `ext/api/`, a file of natives, and a row in `load.MODULES`. None touches anything else.

## Not yet

- An agent has one cursor where you can have many.
- `search` finds text as it is written. It reads no pattern.
- A program run on pipes, by an agent's `shell`, an extension or the registry's git, has no input and writes to no terminal, but it is not cut off from the editor's own: one that opens the terminal itself, as `sudo`, `ssh` and git do to ask for a password, writes over the editor or waits until it is ended. A child in a session of its own is what std's spawn has no switch for yet (mach-std#1315).
- A language server is asked for a whole document's names each time. No ranges and no deltas, which a very large file would want.
- `mide canvas` comes by the socket MCP does, so it reaches an editor only while MCP is on.
- The terminal view has no selection or copy of its own.
- Paste from the system clipboard comes through the terminal's own paste. Copy reaches it through OSC 52.
- No pty outside Linux yet, so no terminal there, and a debugged program's output comes through the adapter.
- One debugged thread is followed. No watch expressions or conditional breakpoints.

## License

mide is licensed under the [MIT License](LICENSE).
