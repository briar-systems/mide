[mide](../README.md) / [core](README.md) / **commands**

# mide.core.commands

the commands: everything a key, the palette or a menu can do, as one table

a command is a row: its name, as a settings file binds it, its title, as the palette
lists it, the chords it starts on, where it applies and the function that runs it. the
key map, the palette and the settings' [keys] table are all read from the rows, so a new
command is one row and one function.

dispatch runs the frame's keys in the order they came, typing what is text into the
document, so a burst of keys does what the same keys would one at a time.

Source: [`src/core/commands.mach`](../../../src/core/commands.mach)

Uses types from [`mide.core.app`](app.md), [`mide.core.choices`](choices.md), [`mide.core.config`](config.md), [`mide.core.panels`](panels.md), [`mide.ui.prompt`](../ui/prompt.md).

| Type | | |
| :--- | :--- | :--- |
| [`Scope`](#scope) | `def` | where a command applies |
| [`Command`](#command) | `rec` | one command |

| Functions | |
| :--- | :--- |
| [`at_place`](#at_place) | whether a command at a place by name applies to what has the keyboard, found by its name as it is used, so what it names may come after it |
| [`holds`](#holds) | whether a command applies where the keyboard is now |
| [`offered`](#offered) | whether a menu offers a command where the keyboard is: one for a single kind of view is offered on that kind alone |
| [`applies`](#applies) | whether a command can be run by its name now, as a key bound to it would run it |
| [`bound`](#bound) | the command a key runs where the keyboard is now, or keymap.NONE |
| [`key_of`](#key_of) | the chord a command is shown with: the last one bound that still reaches it |
| [`bound_to`](#bound_to) | whether a chord reaches a command now |
| [`holder`](#holder) | another command a chord reaches somewhere, or keymap.NONE: what binding the chord anew would take it from |
| [`begin`](#begin) | start the table with the editor's own commands |
| [`add`](#add) | add a command for an owner, in the place of one of that name that was taken away, as its own was when it is loaded again or another extension of its id is loaded in its place |
| [`names`](#names) | whether the editor's own commands are named under a word, as file.open is under file, so no extension may take that word for its id |
| [`call`](#call) | what a command an extension added does: the function it left is called, in its turn |
| [`call_arg`](#call_arg) | the arg of a command that calls a function of an extension |
| [`want`](#want) | ask for a command to be run by its name, as a key bound to it would run it, at the start of the frame after this one |
| [`drop`](#drop) | take away every command an owner added |
| [`chords`](#chords) | the chords that reach a command now, the one it is shown with first |
| [`default_chords`](#default_chords) | the chords a command starts on before any settings, the one it is shown with first |
| [`find`](#find) | the command with a name, or keymap.NONE |
| [`reload`](#reload) | read the settings again and build the key map from the table and the settings' [keys] |
| [`follow`](#follow) | read the settings again when one of their files was changed by something else, as by another editor that is running, so every editor goes by what the files say now |
| [`settings_file`](#settings_file) | the file one source of settings is kept in, owned by the caller, or nil when there is none |
| [`run`](#run) | run one command, when it applies here |
| [`dispatch`](#dispatch) | run this frame's keys, in order: a bound chord its command, text into the document |
| [`write`](#write) | write a document to its file, and do what follows a save |
| [`give`](#give) | give a pane a choice of what it can show |
| [`key_named`](#key_named) | the key that runs a command by its name, written out, or nothing when none does |
| [`whole`](#whole) | a typed path made whole, owned: ~ is the home folder, and a path that starts nowhere is under the folder being worked in |
| [`answer`](#answer) | act on what the prompt came to |
| [`declined`](#declined) | act on a no to the open question, which does nothing but for a question the editor asked that has something for it to do |
| [`agreed`](#agreed) | act on a yes to the open question |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `EDITOR` | `Scope` | `0` | while a document holds the keyboard |
| `APP` | `Scope` | `1` | anywhere but a terminal, which wants the keys itself |
| `ALWAYS` | `Scope` | `2` | anywhere: the keys that move between panes, which a terminal gives up |
| `TREE` | `Scope` | `3` | while the file tree holds the keyboard |
| `CANVAS` | `Scope` | `4` | while the pane the keyboard is in shows a canvas |
| `PANEL` | `Scope` | `5` | while what has the keyboard is of the name the command names, found as it is used: a panel, the views of an opener, or a page when the command may be at one |
| `KIND` | `Scope` | `6` | while it shows a view of the kind the command names |

## Variables

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `all` | `Vector[Command]` |  | every command there is: the editor's own, then what extensions added |
| `stale` | `bool` | `false` | a command was added or taken away since the key map was built |

## Types

### Scope

```mach
pub def Scope: u8
```

where a command applies

### Command

```mach
pub rec Command {
    name:  str;
    title: str;
    keys:  str;
    scope: Scope;
    run:   fun(*App, i64);
    arg:   i64;
    owner: u16;
    off:   bool;
    place: str;
    pages: bool;
    kind:  mide.core.app.Kind;
    hint:  str;
}
```

one command

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | what a settings file calls it |
| `title` | `str` | what the palette calls it |
| `keys` | `str` | the chords it starts on, separated by spaces, the first one every terminal sends |
| `scope` | `Scope` | where it applies |
| `run` | `fun(*App, i64)` | what it does |
| `arg` | `i64` | passed to run, so one function serves a family of rows |
| `owner` | `u16` | who added it: 0 for the editor itself, else the extension, which owns its text |
| `off` | `bool` | its owner took it away. its place is kept, for its owner to give it back |
| `place` | `str` | the full name of the view, the opener or the page it is for, when its scope is one, owned |
| `pages` | `bool` | whether its place may be a page as well as a view |
| `kind` | `mide.core.app.Kind` | the kind of view it is for, when its scope is one kind |
| `hint` | `str` | a word or two the key bar says of it where it applies, or nil for a command not shown there |

## Functions

### at_place

```mach
pub fun at_place(c: *Command, p: *mide.core.panels.Panel, page: str) bool
```

whether a command at a place by name applies to what has the keyboard, found by its name
as it is used, so what it names may come after it

| Parameter | |
| :--- | :--- |
| `c` | the command |
| `p` | the panel with the keyboard, or nil |
| `page` | the name of the page with the keyboard, or nil |

### holds

```mach
pub fun holds(a: *App, c: *Command) bool
```

whether a command applies where the keyboard is now

### offered

```mach
pub fun offered(a: *App, at: usize) bool
```

whether a menu offers a command where the keyboard is: one for a single kind of view is
offered on that kind alone

### applies

```mach
pub fun applies(a: *App, at: usize, why: *Bytes) bool
```

whether a command can be run by its name now, as a key bound to it would run it

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `at` | its index in the table |
| `why` | receives why not |
| **returns** | whether it can |

### bound

```mach
pub fun bound(a: *App, key: loom.core.io.Key) usize
```

the command a key runs where the keyboard is now, or keymap.NONE

the chord's bindings are read from the last, and the first whose command applies here is
the one. a chord bound to nothing is bound to nothing everywhere.

### key_of

```mach
pub fun key_of(a: *App, command: usize, out: *loom.core.io.Key) bool
```

the chord a command is shown with: the last one bound that still reaches it

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `command` | the command's index |
| `out` | receives the key |
| **returns** | whether it has one |

### bound_to

```mach
pub fun bound_to(a: *App, key: loom.core.io.Key, command: usize) bool
```

whether a chord reaches a command now

### holder

```mach
pub fun holder(a: *App, key: loom.core.io.Key, command: usize) usize
```

another command a chord reaches somewhere, or keymap.NONE: what binding the chord anew
would take it from

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `key` | the chord |
| `command` | the command it is not to be |

### begin

```mach
pub fun begin()
```

start the table with the editor's own commands

### add

```mach
pub fun add(c: Command) usize
```

add a command for an owner, in the place of one of that name that was taken away, as
its own was when it is loaded again or another extension of its id is loaded in its place

| Parameter | |
| :--- | :--- |
| `c` | the command, its text copied |
| **returns** | its index, or keymap.NONE when another owner has a command of that name |

### names

```mach
pub fun names(word: str) bool
```

whether the editor's own commands are named under a word, as file.open is under file,
so no extension may take that word for its id

### call

```mach
pub fun call(a: *App, arg: i64)
```

what a command an extension added does: the function it left is called, in its turn

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `arg` | the extension's number above its function's |

### call_arg

```mach
pub fun call_arg(owner: u16, hook: u32) i64
```

the arg of a command that calls a function of an extension

### want

```mach
pub fun want(a: *App, name: str) bool
```

ask for a command to be run by its name, as a key bound to it would run it, at the
start of the frame after this one

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `name` | the command's name |
| **returns** | whether there is one |

### drop

```mach
pub fun drop(owner: u16)
```

take away every command an owner added

### chords

```mach
pub fun chords(a: *App, command: usize, out: *Vector[loom.core.io.Key])
```

the chords that reach a command now, the one it is shown with first

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `command` | the command's index |
| `out` | receives them |

### default_chords

```mach
pub fun default_chords(command: usize, out: *Vector[loom.core.io.Key])
```

the chords a command starts on before any settings, the one it is shown with first

| Parameter | |
| :--- | :--- |
| `command` | the command's index |
| `out` | receives them |

### find

```mach
pub fun find(name: str) usize
```

the command with a name, or keymap.NONE

### reload

```mach
pub fun reload(a: *App)
```

read the settings again and build the key map from the table and the settings' [keys]

| Parameter | |
| :--- | :--- |
| `a` | the app |

### follow

```mach
pub fun follow(a: *App)
```

read the settings again when one of their files was changed by something else, as by
another editor that is running, so every editor goes by what the files say now

| Parameter | |
| :--- | :--- |
| `a` | the app |

### settings_file

```mach
pub fun settings_file(a: *App, from: mide.core.config.Source, at: usize, make: bool) str
```

the file one source of settings is kept in, owned by the caller, or nil when there is none

| Parameter | |
| :--- | :--- |
| `from` | yours, the project's own, or the folder's |
| `at` | for a folder's, the place of the folder |
| `make` | for the project's own, make the folder a project first when it is not one |
| **returns** | yours whenever the host has a config folder, the project's own when the folder opened is a project mide keeps, and the folder's when one is open |

### run

```mach
pub fun run(a: *App, at: usize) bool
```

run one command, when it applies here

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `at` | its index in the table |
| **returns** | whether it ran |

### dispatch

```mach
pub fun dispatch(a: *App)
```

run this frame's keys, in order: a bound chord its command, text into the document

| Parameter | |
| :--- | :--- |
| `a` | the app |

### write

```mach
pub fun write(a: *App, d: *Doc) bool
```

write a document to its file, and do what follows a save

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `d` | the document, which has a path |
| **returns** | whether it was written |

### give

```mach
pub fun give(a: *App, leaf: usize, c: *mide.core.choices.Choice)
```

give a pane a choice of what it can show

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `leaf` | the pane |
| `c` | the choice |

### key_named

```mach
pub fun key_named(a: *App, name: str, out: *Bytes)
```

the key that runs a command by its name, written out, or nothing when none does

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `name` | the command's name, or nil |
| `out` | receives the key, emptied first |

### whole

```mach
pub fun whole(a: *App, text: str) str
```

a typed path made whole, owned: ~ is the home folder, and a path that starts nowhere is
under the folder being worked in

### answer

```mach
pub fun answer(a: *App, ans: mide.ui.prompt.Answer)
```

act on what the prompt came to

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `ans` | the prompt's answer this frame |

### declined

```mach
pub fun declined(a: *App)
```

act on a no to the open question, which does nothing but for a question the editor asked
that has something for it to do

### agreed

```mach
pub fun agreed(a: *App)
```

act on a yes to the open question

| Parameter | |
| :--- | :--- |
| `a` | the app |

