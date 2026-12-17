# Extensions

mide by itself is a text editor with a file tree, panes, terminals, a debugger view and settings. What it knows of any language, and everything else that is not for every person, comes from extensions: a folder holding a manifest and a program in [mevl](https://github.com/briar-systems/mevl).

An extension can add

- languages: how a kind of file is colored, its language server, the tools that build, run, test and format it, and its debug adapter
- settings, shown in the Settings view with the editor's own
- commands, with keys, in the palette and on the key bar
- rows in the right button's menus
- panels: views of rows it fills, with keys of their own
- things that happen by themselves: on a save, on a timer, when a file changes
- programs run apart from the editor, their output handed back
- pages of text in a tab, questions, and lines on the status bar

The modules are declared in `src/ext/api/`, one file each, and those files are the reference: every record's fields and every function, with what each does. `mide ext api <folder>` writes them out, and a running editor keeps them in `~/.config/mide/api/`.

| module | what it is for |
|---|---|
| `mide.language` | a language: files, coloring, server, tools |
| `mide.setting` | settings of the extension's own |
| `mide.command` | commands and their keys |
| `mide.menu` | rows in the menus |
| `mide.view` | panels of rows |
| `mide.event` | saves, opens, closes, timers, watched files |
| `mide.process` | programs run apart from the editor |
| `mide.editor` | the open document, pages, the status bar, questions |

## Where they live

`~/.config/mide/extensions/<account>/<name>/`, one folder each. The id is `account/name`: the manifest's `id` is the name, and the account is whoever publishes it, which for one installed from an index is the account of its repository. The Extensions panel (`Extensions: Show`) installs one there from the indexes `[extensions] registries` names, after a question that names the programs it may start. It also brings those up to date and removes them, and leaves alone a folder put there by hand. Enter on an installed extension opens a page of what it adds and what it said, which is where a failed load says why.

What a program names after its own id, as `todo.add` or the view `todo.list`, the editor keeps with the account before it, as `ann/todo.add`, so two accounts' extensions of one name never meet. A program writes its names without the account, and refers to its own the same way. Its settings are the table `["ann/todo"]` of the settings file.

`api` in the manifest is the least version of the `mide.*` modules it needs, written `"1.0"`. A later minor version of the editor adds and takes nothing away, so an extension loads on any editor with the same major and at least its minor. `api = 1` reads as `"1.0"`.

An extension is loaded again whenever its `extension.toml` or `main.mevl` changes, so writing one is: edit, save, look.

### Working in your own clone

```
mide ext dev ~/src/mide-ext-lua          load it from there
mide ext dev ~/src/exts --as ann         a folder of several, under an account named here
mide ext dev                             each folder, and the extensions it holds
mide ext dev --remove ~/src/mide-ext-lua load from there no more
```

`mide ext dev` keeps the folders in `[extensions] dev` of your own settings file, each an absolute path, or `account=path` when `--as` named the account. A folder holding `extension.toml` is one extension, and any other holds one in each of its folders that does. Each loads from where it is and is watched there, so a save in the clone loads it again, and a running editor takes up a change to the list at once.

Its account is the one its git repository's origin names, read from the `.git/config` of the folder or the repository it is in, a worktree's from its main repository's, so a clone of `https://github.com/briar-systems/mide-ext-lua` (or `git@github.com:briar-systems/mide-ext-lua`) is `briar-systems/lua`. With no origin, or one that names no account, it is `local`. A dev extension loads in place of an installed one of its id, which is set aside and kept on disk as it is, and comes back as soon as no dev folder gives that id. The indexes never update, replace or write over a dev extension, and the Extensions panel marks one `d` and names the folder it loads from on its page.

## An extension

```toml
id      = "todo"
name    = "Todo"
version = "0.1.0"
about   = "the lines that say TODO, in a panel"
api     = 1
runs    = ["grep"]
```

- `id` is the folder's name, lowercase letters, digits and dashes. It names the extension's settings table, and begins the name of every command, panel and page it adds (`todo.show`).
- `api` is the version of the modules it was written for. This editor's is 1.
- `runs` lists every program it may start. A command line whose program is not listed is refused as the extension loads, so the install question tells the whole of it.

```
use mide.command
use mide.editor
use mide.event
use mide.process
use mide.view
use std.parse
use std.text

var PANEL: str = "todo.list"

# grep writes file:line:text, and a row's id is the file and line a choice opens
fun found(code: num, out: str, errs: str) do
    var rows: []view.row = []
    for l in text.split(out, "\n") do
        var parts: []str = text.split(l, ":")
        if parts.len < 3 do
            cnt
        end
        var place: str = parts[1] + ":" + parts[2]
        rows.push(view.row{id: place, text: text.trim(l[place.len + 2..l.len]), detail: parts[1]})
    end
    view.rows(PANEL, rows)
    view.title(PANEL, "Todo {rows.len}")
end

fun look() do
    process.run(process.spec{run: ["grep", "-rnI", "TODO", "."], done: found})
end

fun go(id: str) do
    var parts: []str = text.split(id, ":")
    editor.open(parts[1], parse.num(parts[2]))
end

fun show() do
    view.show(PANEL)
    look()
end

fun saved(path: str) do
    if view.shown(PANEL) do
        look()
    end
end

view.add(view.spec{name: PANEL, title: "Todo", empty: "nothing to do", pick: go})
command.add(command.spec{name: "todo.show", title: "Todo: Show", keys: "ctrl+alt+t", run: show})
command.add(command.spec{name: "todo.refresh", title: "Todo: Look Again", keys: "r", at: PANEL, hint: "look again", run: look})
event.on("save", saved)
```

`mide ext check examples/todo` loads it with no editor and says what it adds:

```
todo 0.1.0
  runs      grep
  view      todo.list left
  command   todo.show [ctrl+alt+t]
  command   todo.refresh [r] in todo.list
```

## How a program runs

The program runs once, as the extension loads, in two seconds at most. What it adds stays. If it left functions to be called, as `run`, `pick`, `done` and the function of an event are, it is kept, and otherwise it is let go and costs nothing more.

Nothing calls a program where a thing happens. A key pressed, a row chosen, a file saved and a program ended each put a call in a queue, and the queue is run once a frame, each call cut off after a quarter of a second. So a program never runs inside the editor's own work, and one that runs on is ended with its failure said, the extension still there.

**Only a person's doing may take the keyboard.** A call is a person's when it comes from a command they ran, a row they chose, an answer they gave, or the end of a program one of those started. Only such a call may ask (`editor.ask`, `pick`, `confirm`) or give a panel or a page the keyboard. What happens by itself may say things and fill panels, and what it shows does not take the place of what is being worked on.

**Programs are run apart.** `process.run` starts a program with its words given one by one, never through a shell, and hands what it wrote to `done` when it ends. Sixteen may run at once for an extension, and 8 MiB of each stream is kept.

**Settings** are in the table of the settings file named by the id, `[todo]`. One declared with `mine` is read only from a person's own file, never a folder's `.mide.toml`, and only such a setting may name a program. Settings files are read after extensions load, so a program reads its settings in `event.on("settings", ...)`, which is also called whenever they change.

## A language

`mide.language` is the largest module, and its file is its guide. In short:

- `syntax` says how text is colored without any server: words, regions (strings and comments), marks, and what a word is by what stands before or after it. `mide ext paint <folder> <file>` shows the result as a letter under each byte.
- `server` is a language server's command line. Names are then colored by what the server says they are, over the syntax's colors, and `server.colors` says what the server's own kinds of name are.
- `build`, `run`, `test`, `format` and `debug` are command lines with holes: `{file}`, `{root}`, `{out}`, and `{name}` for a setting of the extension. A list setting is a whole command line a person can replace or empty.
- `build.problems` says how the build's output is read into the problems list, by line patterns or by paths into JSON records.

```
setting.add(setting.spec{key: "server", kind: "list", list: ["gopls"], mine: true, about: "the language server's command line, empty for none"})

language.add(language.spec{
    id: "go",
    files: [".go"],
    roots: ["go.mod"],
    server: language.server{run: ['{server}'], colors: ["variable.readonly=constant"]},
    build: language.tool{
        run: ["go", "build", "./..."],
        problems: language.reader{lines: ['{file}:{line}:{column}: {message}']},
    },
})
```

Words with holes are written in raw text, `'{file}'`, since `"{file}"` reads `file` as a name of the script.

## Checking

```
mide ext check <folder>...     load each and say what it adds
mide ext paint <folder> <file> show how it colors a file
mide ext api <folder>          write the modules' declarations
mevl check --use <api folder> main.mevl
```

The last needs only mevl, and is how a registry checks an entry with no editor. `mevl lsp --use <api folder>` is a language server for extension programs, which the `mevl` extension starts by itself.
