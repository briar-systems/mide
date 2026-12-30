# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.24.8] - 2026-12-30

### Fixed

- MCP reads and edits now check cached documents against disk even without an open tab. A stale save no longer overwrites an external edit (#247).
- Clean previews no longer stay blank when Git replaces a file during a reload (#248).

## [0.24.7] - 2026-12-30

### Fixed

- Language servers and their workers stop when the last tab or code request no longer needs them, or when their project folder disappears. Removing a worktree leaves unsaved edits intact (#249).
- A busy language server or debug adapter can no longer freeze the editor by filling both ends of its connection (#244).

## [0.24.6] - 2026-12-29

### Fixed

- Fetching an extension from a host with more than eight addresses works. It failed as if the host did not exist (briar-systems/mach-fetch#62).
- Fetching an extension over a connection that goes silent gives up after 20 seconds and tries again. It waited five minutes and then failed (briar-systems/mach-git#38).

### Dependencies

- mach-git `^0.10.4` and mach-fetch 0.9.5.

## [0.24.5] - 2026-12-28

### Dependencies

- mach-tls `^0.21.5` (briar-systems/mach-tls#216). The check of a server's Finished message now keeps the expected value secret until it is compared. No leak was observed.

## [0.24.4] - 2026-12-28

### Fixed

- Refreshing extension indexes and downloading extensions no longer leave two file descriptors open per HTTPS repository on Linux. This takes git 0.10.1 with fetch 0.9.2 (#241).

## [0.24.3] - 2026-12-28

### Fixed

- Keys, pastes and clicks that reach mide at once are acted on in the order they came, in the editor, in boxes and in terminals (#239). An enter right behind a paste came before it, so a command pasted into a terminal was not run, and keys typed right behind the enter that closes a box were lost. Needs loom 0.4.2, which this takes.

## [0.24.2] - 2026-12-26

### Fixed

- mide no longer reads freed memory after an extension is loaded again, updated or removed, which could end it with a segmentation fault (#237). The fix is in mevl 0.12.1.

## [0.24.1] - 2026-12-26

0.24.0 was tagged and never published, as a test failed in its release build (#235). This is it, with that test fixed.

### Changed

- An extension may work for as long as it needs, where mide ended each call after a quarter of a second and each load after two (#233). One that takes longer than a moment goes on for a few milliseconds of each frame, so you can keep typing. After 5 seconds the status bar says so with a Stop button, which "Extensions: Stop the One Running Longest" presses from the keyboard. mide never stops one by itself. A stopped extension stays loaded.
- `mide ext` commands give a program 60 seconds before they end it, so a slow machine no longer changes what a test writes (#233).
- mevl 0.12.0, which can run a call a turn at a time.

## [0.23.0] - 2026-12-26

### Added

- An extension's view is told which of its rows are on screen with `scrolled`, so it can lay its columns out for those (api 1.8, #231).

### Fixed

- A view whose extension sets its columns or rows anew no longer goes blank for a frame (#231).

## [0.22.1] - 2026-12-26

### Changed

- Terminals run on mach-std's `std.process.pty`, where mide had its own code for each system (#218). A terminal task's program is looked up on the `PATH` the task's `env` sets, as other programs mide starts are.

### Fixed

- Ctrl-C works in a terminal when mide itself was started where Ctrl-C is ignored, as from a script's background job (#218).
- On Windows, what a finished program left running on its own goes on when its terminal ends, as on Linux and macOS (#218). A variable a task sets replaces the one that differs only in case.

## [0.22.0] - 2026-12-26

### Changed

- What agents run shows in one Agent Shell tab, with a row of names to pick from, where each agent and each name had a tab of its own (#225). Its place is kept with the panes, and closing it loses nothing.
- Following an agent opens the Agent File view, which shows the file it is in beside your own, where following moved your view and stopped as you typed (#226).
- An agent's changes open no tab. A file it leaves unsaved has one until it is saved, and a preview an agent changes stays a preview (#226).

### Added

- The status bar says how many extensions have updates, and a click there, or "Extensions: Show Updates", lists them. The indexes are read once a day while mide is open as well as when it starts. `check_updates = false` under `[extensions]` turns both off (#212).
- Agents that share one client can each have a cursor of their own, by giving their `name` with what they read and change (#226).

### Fixed

- A window takes in what another one installed, updated or removed. It offered an update already made, and could write `extensions.lock` back as it was before (#212).
- Windows that read an index at the same time no longer break each other's copy of it, which left one of them with no index or a failed read (#212).

## [0.21.2] - 2026-12-26

### Changed

- A terminal's screen is kept by mach-vt 0.1.1, where mide had an emulator of its own (#217, #220). A program that clears the scrollback, as `clear` does, now clears it.

### Fixed

- Exclude shell-populated environment variables (`SHELL`, `PWD`, `SHLVL`, `_`, `IFS`, `OPTIND`, `PPID`) from `mide.sys.proc`'s inherited environment test helper (#221).

## [0.21.1] - 2026-12-25

### Fixed

- A session no longer ends with a segfault now and then as an extension works, as the Git extension does each time the repository changes (#215).
- An `int` an extension writes as a field of a plain record is stored as itself, and an `any` holding an `int` compares right with a constant in a condition. Both come with mevl 0.11.1.

## [0.21.0] - 2026-12-24

### Added

- A row of an extension's view can be a menu (`menu: true`): the editor draws ▾ after it and one press chooses it. This is api 1.7 (#213).
- A list an extension asks to pick from can open on one of its items, as the current one (`at`) (#213).

### Changed

- What a list to pick from says is cut short with … where it does not fit, where the text on the right was left out, and typing finds an item by that text too, after those found by name (#213).

## [0.20.1] - 2026-12-24

### Fixed

- An extension that starts many programs at once, as the Mach one does with several folders open, has those past sixteen wait their turn, where they failed and some folders had no run tasks (#210).

## [0.20.0] - 2026-12-24

### Added

- "View: Projects" lists every project, and opens, renames or deletes the one the list is on. "Project: Open" picks one by typing and "Project: Rename" renames the one that is open. Opening one has the window go to it, keeping the one it leaves as it was (#207).
- A project's name is over the file tree and in the status bar, and in `state` over MCP (#207).

### Changed

- "Project: Save This Folder as a Project" is "Project: Save", as a project may have several folders. On one that is saved already it says so rather than asking for a name again (#207).
- Several folders that are no project are each named over the file tree, where it said how many more there were (#207).

### Fixed

- Adding a folder, or changing a project's settings, in a window opened with `-n` replaced what was saved of the project. "Project: Save" there now asks before it does (#207).
- A file with no name kept its text in a project but came back with a blank tab (#207).

## [0.19.0] - 2026-12-24

### Added

- A project can have several folders. "Project: Add Folder" and "Project: Remove Folder" change which, `mide <folder> <folder>` opens several, and the list is kept with the project. The file tree has a root for each, `Ctrl+O` goes through all of them, and building, tests, tasks and new terminals are for the folder of the file being worked on (#197, #198).
- Each folder's `.mide.toml` holds for its own files, language tools and tasks. The first folder's is also the window's (#197).
- Over MCP, `state` lists the folders, `files` and `search` can be kept to one with `folder`, `shell` starts in the one `folder` names, and an agent working in any of them finds the window (#198).
- Extensions can ask for every folder of the project and for the one being worked in (`editor.folders`, `editor.working`), are told as either changes (the events `folders` and `working`), offer tasks for one of them, and read a setting as it holds for a path. A test script has `join` and `leave`. This is api 1.6 (#199).

### Changed

- Tabs of files with the same name show as much of the path as tells them apart, as `core/files.mach` and `ui/files.mach` (#198).

## [0.18.0] - 2026-12-24

### Added

- Preview tabs: a file that is only looked at, by a click in the file tree, by going to a definition or a problem, or by following an agent, opens in a tab whose name is in italics, which the next one takes over. It stays once it is changed, saved, double clicked or moved, or with `Alt+K`. `preview_tabs` in `[ui]` turns this off (#195).
- `open` over MCP opens a preview, and takes `keep` to have the tab stay. `state` says which tabs are previews (#195).

### Changed

- `code` over MCP leaves no tab for a file it is asked about (#195).

### Fixed

- A file closed and opened again is at a version of its own, so a change an agent places by a version it read before is refused (#195).

## [0.17.0] - 2026-12-24

### Added

- `files` and `search` take `ignored`, which has them go into the folders the settings skip, as `dep` and `node_modules` (#187).
- `read` takes `max_bytes`, the most its answer may have. It stops at the end of a line and says where to go on from, and a terminal gives the last lines that fit (#188).
- What an agent is told when it connects ends with the arguments of the tools used most, so a client that reads a tool's schema only when it needs it can call them at once (#189).

### Fixed

- The file finder, `files` and `search` end in a folder with links that lead back into it. A linked folder is gone into once, however many links lead to it (#187).
- `read` counts the rows of an extension's view from 1 as it does all lines, where `from` left out the row it named, and `from` and `count` are kept to for the problems, the tasks and the extensions too (#188).
- What `canvas` and `shell` are for is read whole in Claude Code, which cut both off at 2,048 characters. How a program draws is said by the arguments it is about (#190).

## [0.16.1] - 2026-12-23

### Fixed

- What is seen as one character is one character everywhere: a letter and its marks, a flag, or an emoji such as a warning sign, a thumb with a skin tone or a family. What follows one on a line is in its place, the caret steps over it and `Backspace` takes it whole, and lines are not cut inside it (#184).
- A terminal and a canvas show them too, where they showed a letter without its marks and an emoji as its parts (#184).

## [0.16.0] - 2026-12-23

### Added

- Extensions: a view is told how wide its detail is, beside its rows or in a box, with `detail_resized` and `view.detail_width`, so it can set a text there in lines that fit (api 1.5) (#180).

### Fixed

- The detail of another row is shown from its top, where it kept how far the one before was scrolled, and the page keys scroll it by a page each time (#180).
- Extensions: `view.wrap` counts the blanks either side of a badge, which it left out, so a line of badges was longer than the width it was set in (#180).

## [0.15.0] - 2026-12-23

### Changed

- A view under 100 columns wide gives its list the whole height, where the detail of what the list is on took half of it. A line under the list says what that is in short, and `Tab`, or `Enter` in Extensions, opens the detail in a box over the screen, as does a press on the line. The view's own keys work in the box, and `Esc` closes it. This is so in Tasks, in Extensions and in the views of extensions (#178).
- The arrows and page keys scroll through the text of an extension's detail, up as well as down, where they went past it to the next row that can be chosen (#178).
- Buttons take a line less where none of a row of them says why it is off (#178).
- Extensions breaks what it says of an extension over lines, where it cut it at the width (#178).

### Added

- Extensions: `view.detail` takes `brief`, what the line under a narrow view says of the row its cursor is on (api 1.4) (#178).

## [0.14.1] - 2026-12-23

### Changed

- `search` looks through whole lines together rather than one after another, some fifteen times as fast where few of them match. With `any_case`, text as it is written matches letters past ASCII in either case too, as a pattern did (#174).

## [0.14.0] - 2026-12-23

### Changed

- The view of the commands agents ran is named Agent Shell rather than Runs, and `read` takes it as view `shell` (#168).
- Each agent has an Agent Shell of its own, where all of them shared one and their output was mixed. One whose agent has gone is taken over by the next (#171).

### Added

- `shell` takes `name`, the title of the tab the command is shown in, which is used again for the same name (#171).

## [0.13.0] - 2026-12-23

### Added

- `search` takes `regex`, which has an agent look for a pattern in RE2's syntax, in files as the editor holds them. A search takes time in proportion to what it reads whatever the pattern, and a pattern that is not one is refused with what is wrong and where (#158).
- `files` and `search` take `hidden`, which goes into folders whose names start with a dot, all but `.git` (#158).
- `replace` takes `edits`, several replacements in one file found in it as it is, made as one undo step or not at all, with the one at fault named (#159).
- `replace`, `edit` and `write` take `tab`, which when false changes and saves a file that is not open without leaving a tab for it. Its undo is kept, the language server follows it, and a file left unsaved is given a tab all the same (#159).
- `shell` takes `until_exit`, which waits for a command, or a run started before, until it ends, however long that is, and answers with its exit code and the output not given yet. Calls made meanwhile are answered as they come, so another can end it (#160).
- An agent's client can give up on a call, and one that asks to be told of a call's progress is told every ten seconds that it is still going. A ping is answered while a call is waited on (#160).

## [0.12.2] - 2026-12-23

### Changed

- mide builds on mach-std 11, with mevl 0.11.0 and the releases of its other libraries that do. Extensions need no change (#161).
- Building mide needs mach 8.24.0 or later, which fixes wrong code in optimized builds (#161).

### Fixed

- A program the editor runs, outside a terminal, no longer starts with SIGPIPE ignored on Linux and macOS, so one that writes to a pipe nobody reads ends as it does from a shell (#161).

## [0.12.1] - 2026-12-22

### Changed

- Extensions run faster, on mevl 0.10.0: by mevl's measure, recursive calls take about 30% fewer cycles and loops 10 to 40% fewer. Extensions need no change.
- Building mide needs mach 8.20.4 or later.

## [0.12.0] - 2026-12-21

### Changed

- Extensions run on mevl 0.9.0, which has `int`, a whole number that is never `nil`, and changes what some programs mean: `text.find` and `list.find` give `0` where they gave `nil`, the positions and counts `std.text` and `std.list` take are `int`s, and `v as T` fails on a value that is not a `T`. An extension that no longer fits is refused as it loads, with the lines that need a change, so update your extensions after updating mide. The Git, Hex and Markdown extensions have releases for this version (#153).
- `editor.line`, `editor.column`, `event.every`, `event.after`, `process.run`, `view.width` and `view.measure` give an `int`, which goes wherever a `num` does (#153).

### Fixed

- A column's width in `view.column` can be an `int`, as a length is (#153).

## [0.11.0] - 2026-12-21

### Changed

- The state folder is the one the system keeps for it: `~/Library/Application Support/mide` on macOS, where it was `~/.local/state/mide`. Projects kept in the old folder come along the first time mide starts, with their unsaved text and their own settings, and one that can't be brought stays where it is and mide says so. Linux keeps `~/.local/state/mide`, and Windows its local app data. An editor of an earlier version still running on macOS is not seen by the new version's agents until it is restarted (#148).
- Building mide needs mach 8.19.1 or later (#146).

## [0.10.0] - 2026-12-21

### Added

- Terminals on macOS and Windows. The Terminal view, runs and tests that run in a terminal, and stopping them now work there: macOS through a pseudo terminal as Linux has, Windows through a pseudo console (ConPTY, Windows 10 1809 or later) in a job, so stopping a run ends everything it started. The default shell on Windows is `%COMSPEC%`. A debugged program on Windows gets no terminal of its own, since a pseudo console has no path a program opens (#141).

### Changed

- The palette, every question asked with a line of text, extensions' `editor.pick` and `editor.ask`, and the yes or no question are popups like the Settings and Tasks ones: the same frame, a key bar in the box that names every key they take, the same on the editor's key bar, and a press on a key's name doing what the key does. The palette shows "nothing matches" where nothing does (#46).
- A project's terminal comes back as a new shell in the project's folder, and a terminal tab is named Terminal rather than the title its program sets (#141).

### Fixed

- An extension whose compile runs out of memory fails to load, saying so, and mide goes on, on mevl 0.8.0 (#143).

## [0.9.2] - 2026-12-18

### Fixed

- A terminal takes the editor's keys only while its program runs: the Output view with nothing run, or after its program ended, and a Terminal whose shell exited leave Ctrl+P and the rest to the editor, and their key bar names them (#135).
- In the Tasks view, New asks for the new task's name and then leaves the keyboard on its keys, a key's popup says where its value is from and offers Reset only when the task sets it, and a new task's commented example lists every key in the view's order, so each key set takes its own line (#136).

## [0.9.1] - 2026-12-18

### Fixed

- An idle editor showing the empty pane no longer uses a whole core: loom 0.2.1's `rows.reveal` asks for a frame only when the list scrolled (#132).
- The wheel scrolls the empty pane's list past its highlighted row, which is brought back into view only when the keys or a search move it (#132).

## [0.9.0] - 2026-12-18

### Added

- A command the key bar names runs on a click, as its key does, where the keyboard is (#114).
- The Debugger view has buttons to start, continue, pause, step over, into and out, and stop, each greyed where the debugger's state does not take it (#115).
- The find bar has buttons for previous, next, replace, replace all, find only and close, those it has room for. Its fields narrow while replacing (#116).
- The document and pane menus have Build, Build and Run, Run Tests, Debug and Choose What Runs, and Stop while something runs (#117).
- The status bar's items do what they name on a click: the problem counts open Problems, Ln and Col go to a line, the language opens its extension's settings, the indentation the indentation settings, the agents line follows or stops, and what runs shows its output or the debugger (#118).
- `Settings: Indentation` and `Settings: This Language's` open the settings view on those settings (#118).
- The Output view with nothing run has Build, Build and Run and Run Tests buttons, and the Tasks view with no task picked has a New button (#119).
- In the Settings view, the picked row has a Reset button when it holds a value of a file's or a key bound anew, and the search has a Clear button (#120).
- A menu lists the commands of what was pressed first, as a panel's own, then those that apply anywhere (#129).

## [0.8.0] - 2026-12-18

### Added

- The Extensions view has a button for each of its own commands, Update All, Read Indexes, Add Repository and Add Dev Extension, so the mouse reaches them as the keys do (#110).

## [0.7.0] - 2026-12-18

### Added

- Tasks: build, test and run are named tasks, each with the tasks it `needs` run first, each once, side by side where they can be, and a failure stops the rest. A `background` task is needed once its output holds its `ready` text and runs on until stopped, for any chain that needs it. Any task's output can be read for problems with `problems = "<language>"`. `group` puts a task under `F7`, `F6` or `Ctrl+F5` and `F5`. A language's build, run and test tools are its own tasks, so a project in a standard form builds, runs and tests with no settings (#104).
- Extensions offer tasks with `language.offer`, at api 1.3 (#105).
- The Tasks view lists every task and changes each key of one in a popup, writing that key alone to the file the task is from. A task offered or the language's is kept in the project's settings first (#106).
- `tool = "build"`, `"run"` or `"test"` starts the project's language's tool, which is how a kept language task is written. A task's command fills its holes as a tool's does: `{args}` alone is where the args go, and a word whose hole is empty is left out (#104).

### Changed

- Moving a task to the folder's `.mide.toml` to share it takes it out of the project's own settings, where a copy left there was hidden by it (#106).

### Removed

- `[[run]]` and `[[test]]`, which `[[task]]` replaces: a settings file that still has them says so. `with` is `needs` on a background task, and `build = true` is `needs = ["build"]` (#104).
- `language.offer(runs, tests)` from api 1.2, which `language.offer(tasks)` replaces (#105).

## [0.6.1] - 2026-12-17

### Fixed

- An install or update asked for while the indexes are being read waits for them, so it goes by the pins they hold and not their old copies' (#100).

## [0.6.0] - 2026-12-17

### Changed

- mide embeds mevl 0.7.0. An extension is compiled to an image and the image loaded, and a vm that runs out of memory ends without taking the editor with it (#90).

## [0.5.0] - 2026-12-17

### Added

- Runs and tests: `[[run]]` and `[[test]]` tables in any settings file, each named, saying what is built first, the program or command line started, its arguments, folder and environment. A later file's run replaces one of the same name whole. "Run: Choose What Runs" (`Alt+F5`) picks the run `Ctrl+F5` and `F5` start, kept with the project, begins a new one in the project's or the folder's settings, and copies one into the folder's `.mide.toml`. "Test: Choose the Tests" picks what `F6` runs (#86).
- A run or a test names runs to start alongside it, `with = ["server"]`, each started before it in a terminal of its own with a tab in the Output view, and stopped with it (#89).
- A project's own settings, private to you and kept beside its state in mide's state folder, read over yours and under the folder's `.mide.toml`. The Settings view's "Changes go to" picks yours, this project's or this folder's, each setting says which file its value comes from, and "File: Open With..." can keep a pattern in any of the three. "Settings: Open This Project's Settings File" opens it. A folder becomes a project at the first setting kept for it (#85).
- A run or a test can start `artifact = "name"`, the file the last build wrote for that artifact, read from the build's report by the language's reader. Extensions offer runs and tests for the folder with `language.offer` (api 1.2), listed in the `Alt+F5` chooser as theirs, beneath every run a settings file names, and kept in the project's own settings from there. A reader names each output a build wrote with `outputs`, `output_name` and `output_path` (#87).
- `process.run` starts the program a `mine` setting of the extension names in place of the one its manifest lists, as a tool's command line does (#95).
- Extension api 1.2, given from mide 0.5.0, so an extension can lay text out in a view as a page is, designed against a table inside a list inside a quote. A part is `bold`, `italic`, `underline`, `strike` or `dim`, and takes the syntax classes as tones, `keyword` to `punct`, colored as the theme colors code. `view.width(name)` and a view's `resized(width)` give the cells its rows have as it is drawn and resized. `view.measure(text)` counts the cells a text takes, wide characters and tabs counted. `view.wrap(parts, cells, first, rest)` sets styled parts in lines, cut at blanks and through words too long, each line led by `first` or `rest` parts whose cells count, so a bullet's hanging indent and a quote's bar compose to any depth. `view.color(text, language)` gives a text's lines colored as a language is by whichever extension added it, the language named by its id, its name or a file ending, as a fence's word is. A view's `side` may be `"beside"`, a pane to the right of the document being worked on. `event.on("change")` tells of an open document's text changing, once a turn, and `editor.text(path)` reads the document open on a path. `mide ext test` writes a part's styles and a view's width, gives a view on screen 80 cells, and takes `resize <view> <cells>` and `edit <path>` steps (#83).

### Changed

- `[run] program` and `[run] args` are gone: a `[[run]]` says both. A file with them is told so (#86).
- "Settings: Open This Folder's Settings File" is the command `app.folder_settings`. `app.project_settings` opens the project's own settings (#85).

## [0.4.0] - 2026-12-17

### Added

- `mide ext compile <folder>...` compiles an extension's program, `main.mevl` and every file it uses, found as the editor finds them, against the `mide.*` this mide gives it, with `std.file` and `std.console.read` refused as a load refuses them, and runs none of it. Each problem is said as the editor says it, by the file's path in the extension's folder, `lib/diff.mevl:3:7`, and it fails when one does not compile. An index checks the sources it is sent with it and needs no mevl of its own (#76).

### Changed

- mide embeds mevl 0.6.0, which checks a program would load without running any of it (#76).

## [0.3.1] - 2026-12-17

### Fixed

- `mide ext run` writes what a program writes byte for byte, where it cut each write at its first NUL (#77).

## [0.3.0] - 2026-12-17

### Added

- An extension's `extension.toml` names the least mide it runs on, `mide = "0.3.0"`, in place of the api it needs, and is given what that release gives: the `mide.*` modules at the api it gives and the mevl it embeds. An extension that needs a newer mide is refused at install and at load with both versions named, and the Extensions view shows it as needing a newer mide, never as installable. An index's entry and `extensions.lock` record the mide a pin needs the same way (#67).
- mide is the whole toolchain for an extension, with no mevl binary of its own: `mide ext run <file>` runs one of an extension's files with no editor, as its unit tests in `test/unit/all.mevl`, loaded exactly as the editor loads `main.mevl` with the stage of `mide ext test` behind `mide.*`, and given `std.file` and `std.console.read` as the author's own tests, and `mide ext lsp` serves an editor the mevl language with `mide.*` known (#67).
- `[files] open_with` says which opener a file opens in: a file pattern to an opener's id, as `briar-systems/hex.bytes`, or `text`, in your settings and a folder's `.mide.toml`, the folder's over yours. Its longest pattern that fits is chosen before any extension's patterns and the binary sniff, from the file tree, `Ctrl+O`, the command line, a project restore, `editor.open` with no opener and the MCP `open` tool. An opener it names that is not installed falls back to the usual choice and says so once. The Settings view edits it as a table of patterns and openers, picked from the installed ones. "File: Open With..." opens a file in any opener that can take it, or as text, from the palette, the file tree's menu and a tab's menu, and can keep the choice as a pattern in your settings or the folder's. The MCP `open` tool takes `with`, an opener or `text`, and now opens a file in an opener's view as the editor does. A project keeps a file an opener showed, and opens it there again (#68).

### Changed

- A manifest, an index entry or a lock pin with only `api` still loads: `api = 1` or `"1.0"` reads as mide 0.1.0 and `"1.1"` as 0.2.0. A call that uses what came in a later api than the extension is given now names the mide that gives it, `mide = "0.2.0"` (#67).
- An extension's program finds every file it uses in the extension's folder, whichever of its files it starts at, and what it is told when one does not compile names the file as it is in that folder, `lib/diff.mevl:3:7`, in place of its whole path (#67).

### Fixed

- A settings file mide starts, as a folder's first `.mide.toml`, quotes an extension's table, so it can be written once any extension declares a setting (#68).

## [0.2.4] - 2026-12-17

### Security

- An extension's program is no longer given mevl's `std.file` or `std.console.read`, so it cannot read or write files behind the editor's back or take its input. One that names them does not load. It reads files through `mide.file`, and what it prints is still kept with it (#70).

## [0.2.3] - 2026-12-17

### Changed

- Extensions are compiled by mevl 0.5.0, so a program can lay out a value in its interpolation braces: `"{x:.3e}"`, `"{byte:02X}"`, `"{name:<10}"`, `"{price:.2}"` (#62).

### Fixed

- A command, a key or a detail button an extension receives no longer runs ahead of the `moved` for where the cursor went. While the extension's focused view owes a `moved` for a row not filled yet, as after `Ctrl+Home` on a view filled on demand, the call waits in the editor and is posted right after that `moved`, or as soon as the fill fails or the view no longer owes it. Calls to other extensions are not delayed. Wherever the editor moves a view's cursor itself, as a jump, a step along its stops onto another row or `view.count` pulling it back onto the last row, it scrolls that row into view, in the editor and `mide ext test` alike, so the `moved` is always told. A call that still waits after 500 ms is let go and said as a bug where the extension's failures are (#59).

## [0.2.2] - 2026-12-17

### Security

- A project keeps a canvas's command and its folder, and not the environment `mide canvas` was started in, which held whatever the shell held, tokens included. A restored canvas runs its command with the editor's environment, and a state written before keeps its environment no longer: it is not used, and the next save leaves it out (#57).

## [0.2.1] - 2026-12-17

### Fixed

- `mide ext test` writes a hidden side view again only when it changes, where since 0.2.0 the step after a `hide` wrote it as if it were new. A file's view, whose tab closing ends it, is still forgotten (#54).

## [0.2.0] - 2026-12-17

### Changed

- Extensions install from indexes, git repositories of pins named by `[extensions] registries`, a list that starts as `https://github.com/briar-systems/mide-ext`. A pin names an extension's own repository, the commit of a release tag and the hash of its files. The editor fetches the source at that commit with no git on the PATH, refuses it when its files do not hash to the pin or its manifest names other programs than the pin does, and only then installs it. The indexes are read in the background as the editor starts. `[extensions] registry` is read once into the list and said, so the file comes to name the list (#10).
- An extension's id is `account/name`, kept at `extensions/<account>/<name>/`. The commands, views and pages its program names after itself, and its settings table, carry the account, as `briar-systems/git.show` and `["briar-systems/lua"]`. No extension's program changes. Extensions the old registry installed move under `briar-systems/` as the editor starts, and their index's pin brings them up to date. A settings table named by an extension's bare name is now named by its full id (#10).
- An extension's `api` is `"major.minor"`, the least it needs, and `api = 1` reads as `"1.0"` (#10).
- The Extensions panel is the Extensions view, a tab where documents open: one list sorted by name with the picked extension's detail beside it, or under it below 100 columns. `Tab` cycles the filters All, Installed, Updates, Available and Dev, each with its count, and `/` searches. A STATE column says what an update would bring or ask for, a failed load, a dev folder, an install by url, or another index. The detail has where the extension loads from, its pin, source, api, the programs it may start and whether they were agreed to here, what it adds and what it said. Its actions are buttons that name their keys, greyed with a reason where they do not apply: install `i`, update `u`, remove `d`, settings `s`, a terminal in its folder `o`, and stop dev `x`. Update all `ctrl+u`, read indexes `r`, add repository `a` and add dev extension `n` are on the key bar. The header shows each index's last read: when, still reading, or why it failed. Marking several to install at once is gone, and `Extensions: Install From a Repository` is `Extensions: Add Repository` (`extensions.add_repository`) in the view (#12).
- An empty pane's chooser takes typing at once into a search that narrows its list with the palette's fuzzy match, best first. Enter takes the first match, or the row the arrows moved to, and Esc clears the search. With nothing typed the choices stand under headings: the open documents, the one being worked on first, with Open a File and New File, then the views, now with Runs while one is on screen, then the panels extensions fill. Each row has a short note and the key of the command that shows it. `Pane: Add a View` lists the same choices with their keys. A click anywhere in a pane gives it the keyboard, where before a click in an empty pane below its list, or on part of a view no widget covered, did nothing (#31).
- The Settings view is in categories, listed at the left with their counts: Editor, Interface, Theme, Syntax, Files, Run and Tools, Extensions, MCP, Keys, and one for each extension with settings. A category is the setting's own, not its table's. `Tab` moves between them and the search spans the one shown. Every kind of setting but a yes or no, which flips where it is, opens a popup made for it, all one widget: a name, what it does, where its value is from, a Reset (`Ctrl+R`), and a key bar naming every key it takes. A number steps within its range and is checked as typed, a choice is a list with a line about each value, a list is edited entry by entry with each entry checked and the reason for a refusal shown, a color has the theme's colors as swatches and live hex input beside what it was and its default, a style adds its attributes and a preview, and a key clash names every command the chord runs before `Enter` takes it (#39).
- Changing a setting in the view keeps a comment after the value on its line, and a value read from the file no longer takes that comment in (#39).
- The extension api is 1.1 (#39).
- The settings folder is `mide` in the host's config folder as std finds it: unchanged on Linux, `~/Library/Application Support/mide` on macOS when `XDG_CONFIG_HOME` is not set (settings in `~/.config/mide` there are not moved), and `%APPDATA%\mide` on Windows, where none was found before. Fetched indexes, sources and `approved.toml` are kept in `mide` in the host's cache folder, apart from the settings (#25).

### Added

- An open document taller than its pane has a scroll bar at its right edge, its thumb the part in view. A press on the track brings that place to the middle of the view, and the thumb drags to scroll. The track marks errors and warnings in their problem colors, the find bar's matches and the cursor's line, the most severe where several share a cell, as they change. `ui.scrollbar` turns it off, and `scrollbar_track`, `scrollbar_thumb` and `scrollbar_match` under `[interface]` color it (#38).
- A folder can be made a project, which opens where it was left off: its panes with their sizes, folds and focus, each pane's tabs in order, every file's cursors, selections and scroll, unsaved text, terminals as new shells in their folders with their titles, canvases with what was drawn and their programs run again, the folders open in the file tree, and the Settings and Extensions views' searches. `Project: Save This Folder as a Project` makes one, under a name, and its state is kept in the machine's state folder as things change and as the editor quits. `mide .` resumes a project, `mide . -n` opens it fresh, `mide -p <name>` opens one from anywhere, `mide projects` lists them, and `Project: Delete` or `mide projects --delete <name>` makes the folder plain again. A changed file under kept unsaved text asks which to keep. A terminal's tab says the title its program gives it (#37).
- A `choice` kind of extension setting (api 1.1): `choices: [setting.choice{name, about}]`, one of which it starts as, picked from a list in the Settings view. A value in a file that is none of them is said and passed over (#39).
- A tab moves within its pane. `Pane: Move Tab One Place Left` and `Right` (`Alt+Shift+PageUp` and `Alt+Shift+PageDown`, also `Ctrl+Shift+PageUp` and `Ctrl+Shift+PageDown`) are on the tab's menu too. A tab dragged along a row of tabs, its own pane's or another's, goes to the place between two tabs it is let go at, which the `drop_target` style shows as it is dragged. A kept arrangement keeps where `file` stands among a pane's views (#19).
- `extensions.lock` beside the settings records each installed extension's pin. A settings folder with a lock installs the same pins where they are missing, from a cache of verified sources when it has them (#10).
- `Extensions: Install From a Repository` installs an extension from a repository no index names, at its default branch, pinned to the commit it was fetched at (#10).
- `mide ext dev <path>` loads the extension in a folder an author works in, or each in a folder of them, from where it is, in place of an installed one of its id. It is kept in `[extensions] dev`, which a running editor takes up as it changes, and is watched and loaded again on save. Its account is its clone's git origin's, `local` with none, or `--as <account>`. The installed copy is set aside, never updated over, and comes back with `mide ext dev --remove <path>`. `mide ext dev` lists the folders and what each holds, and the Extensions view says which are dev (#11).

- Extension api 1.1, for an extension whose manifest says `api = "1.1"` and refused one that says `1.0`. Rows of colored parts with graph lanes and filled badges. Columns with a header, cut short with `…`, changed with `view.columns`. Rows filled on demand for the rows on screen, with `view.count`, `view.changed` and `view.select_at` to a row and a stop. `moved`, and a cursor among a row's parts that are stops, counted from 1 across the row. Views where documents open (`side: "main"`) with a detail beside them, or under them below 100 columns, with columns of its own headed just over the first row set in them, that takes the keyboard on `Tab` and has buttons that name their keys and are greyed with a reason. Folding headings. `editor.opener` opens files in an extension's views: a fitting pattern first, the longer first, then a binary one, else text, and an open that fails falls back to text and says why. `editor.open` with an opener's name opens a file in that opener's view. `view.focused()` names the view a command runs in. A command's `at` is found by name as it is used, so it may come before its view, and `mide ext check` and the Extensions view say what each is at: a view, an opener, or a page or later view. `File: Open as Text`. The event `closed`. `mide.file` reads part of a file and its size. A page's `language`, commands at a page, `editor.copy`, `editor.ask` for lines, and `process.spec{env}`. `view.state` keeps a text for a view with its project, handed back to the view's `restore` once each time the project opens. Every 1.1 feature, the `choice` setting of #39 among them, is refused a 1.0 extension by the one gate, `host.needs`, with the same message. `mide ext test` drives and records all of it, with `file` fixtures, `out` and `err` lines of exact bytes in a quoted word, and the steps `scroll`, `move`, `fold`, `pick`, `press`, `write` and `cursor`, with `moved` called from code the test and the editor share. The Extensions view and extension views draw their columns, detail and buttons from shared parts (#33).
- `mide ext test <folder>` runs an extension's tests: each `test/<name>.test` script runs commands, saves files with given text, changes settings, chooses rows, answers questions and lets time pass, with fixtures for the programs the extension starts, so nothing runs and CI needs only a mide release. What the extension did (panel rows, pages, status and messages, the settings it read, the command lines it started) is set against `test/<name>.out`, the differences printed and the exit status 1 on any, and `--write` writes the goldens (#14).

### Removed

- `examples/` and `doc/extensions.md`. An extension starts from the template repository [briar-systems/mide-ext-template](https://github.com/briar-systems/mide-ext-template), whose README is the guide to writing one (#13).

### Security

- A pin of `extensions.lock` installs with no question only when someone on this machine agreed to it and every program it may start, as `approved.toml` in the machine's cache records. The others are asked about once, together, so a lock that came with someone else's settings starts nothing unasked (#24).

### Fixed

- A `shift+<letter>` chord fires from a terminal that sends shift with a letter as the plain capital, as tmux does without extended keys. A capital is read as its lowercase with shift, whatever else is held, and the settings no longer call such a chord one some terminals cannot send (#49).
- Lines an extension asked for give the keyboard back to the tab that had it when they are saved or closed, where it went to the pane's most recent page (#50).
- A list setting reaches an extension's program as a `[]str` when the program names that type, so `var words: []str = setting.get("words")` holds it. A program that never names `[]str` still gets a `[]any` (#34).
- A kept arrangement that holds an extension's panel reads back: a view's name with more than letters, digits, `_`, `-` and `.` in it, as `briar-systems/git.changes`, is written in single quotes, so its `/` is not read as a cut (#41).

## [0.1.0] - 2026-12-16

### Added

- The first release: a terminal IDE in one static binary, with panes that hold any view (files, documents, an outline, problems, terminals, program output, the debugger, settings).
- Extensions in mevl, which add languages (coloring, language servers, build, run, test, format, debug), settings, commands, menus, panels and events, and install from the registry through the Extensions panel.
- An MCP server through which an agent reads, edits, runs and draws in the editor the user is watching.
- Builds for Linux (x86_64, aarch64, riscv64), macOS (x86_64, aarch64) and Windows (x86_64).

[Unreleased]: https://github.com/briar-systems/mide/compare/v0.24.3...HEAD
[0.24.3]: https://github.com/briar-systems/mide/compare/v0.24.2...v0.24.3
[0.24.2]: https://github.com/briar-systems/mide/compare/v0.24.1...v0.24.2
[0.24.1]: https://github.com/briar-systems/mide/compare/v0.23.0...v0.24.1
[0.23.0]: https://github.com/briar-systems/mide/compare/v0.22.1...v0.23.0
[0.22.1]: https://github.com/briar-systems/mide/compare/v0.22.0...v0.22.1
[0.22.0]: https://github.com/briar-systems/mide/compare/v0.21.2...v0.22.0
[0.21.2]: https://github.com/briar-systems/mide/compare/v0.21.1...v0.21.2
[0.21.1]: https://github.com/briar-systems/mide/compare/v0.21.0...v0.21.1
[0.21.0]: https://github.com/briar-systems/mide/compare/v0.20.1...v0.21.0
[0.20.1]: https://github.com/briar-systems/mide/compare/v0.20.0...v0.20.1
[0.20.0]: https://github.com/briar-systems/mide/compare/v0.19.0...v0.20.0
[0.19.0]: https://github.com/briar-systems/mide/compare/v0.18.0...v0.19.0
[0.18.0]: https://github.com/briar-systems/mide/compare/v0.17.0...v0.18.0
[0.17.0]: https://github.com/briar-systems/mide/compare/v0.16.1...v0.17.0
[0.16.1]: https://github.com/briar-systems/mide/compare/v0.16.0...v0.16.1
[0.16.0]: https://github.com/briar-systems/mide/compare/v0.15.0...v0.16.0
[0.15.0]: https://github.com/briar-systems/mide/compare/v0.14.1...v0.15.0
[0.14.1]: https://github.com/briar-systems/mide/compare/v0.14.0...v0.14.1
[0.14.0]: https://github.com/briar-systems/mide/compare/v0.13.0...v0.14.0
[0.13.0]: https://github.com/briar-systems/mide/compare/v0.12.2...v0.13.0
[0.12.2]: https://github.com/briar-systems/mide/compare/v0.12.1...v0.12.2
[0.12.1]: https://github.com/briar-systems/mide/compare/v0.12.0...v0.12.1
[0.12.0]: https://github.com/briar-systems/mide/compare/v0.11.0...v0.12.0
[0.11.0]: https://github.com/briar-systems/mide/compare/v0.10.0...v0.11.0
[0.10.0]: https://github.com/briar-systems/mide/compare/v0.9.2...v0.10.0
[0.9.2]: https://github.com/briar-systems/mide/compare/v0.9.1...v0.9.2
[0.9.1]: https://github.com/briar-systems/mide/compare/v0.9.0...v0.9.1
[0.9.0]: https://github.com/briar-systems/mide/compare/v0.8.0...v0.9.0
[0.8.0]: https://github.com/briar-systems/mide/compare/v0.7.0...v0.8.0
[0.7.0]: https://github.com/briar-systems/mide/compare/v0.6.1...v0.7.0
[0.6.1]: https://github.com/briar-systems/mide/compare/v0.6.0...v0.6.1
[0.6.0]: https://github.com/briar-systems/mide/compare/v0.5.0...v0.6.0
[0.5.0]: https://github.com/briar-systems/mide/compare/v0.4.0...v0.5.0
[0.4.0]: https://github.com/briar-systems/mide/compare/v0.3.1...v0.4.0
[0.3.1]: https://github.com/briar-systems/mide/compare/v0.3.0...v0.3.1
[0.3.0]: https://github.com/briar-systems/mide/compare/v0.2.4...v0.3.0
[0.2.4]: https://github.com/briar-systems/mide/compare/v0.2.3...v0.2.4
[0.2.3]: https://github.com/briar-systems/mide/compare/v0.2.2...v0.2.3
[0.2.2]: https://github.com/briar-systems/mide/compare/v0.2.1...v0.2.2
[0.2.1]: https://github.com/briar-systems/mide/compare/v0.2.0...v0.2.1
[0.2.0]: https://github.com/briar-systems/mide/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/briar-systems/mide/releases/tag/v0.1.0
