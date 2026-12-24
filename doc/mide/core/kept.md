[mide](../README.md) / [core](README.md) / **kept**

# mide.core.kept

what a project keeps of the editor, as the text of its state file and back

    version = 1
    layout  = "files:28 | (file#0,*file#1 / terminal#2:12)"
    focus   = 1
    docs    = 1
    run     = "game"
    test    = "unit"
    folders = ["/home/ann/src/loom"]

    [views]
    open       = ["/home/ann/src/mide/src"]
    settings   = "tab"
    extensions = "lua"
    filter     = "Installed"

    [[tab]]
    kind    = "file"
    path    = "/home/ann/src/mide/src/main.mach"
    cursors = [[12, 4, 12, 9]]
    top     = 3

    [[tab]]
    kind    = "file"
    path    = "/home/ann/src/mide/firmware.bin"
    opener  = "briar-systems/hex.bytes"
    preview = true

    [[tab]]
    kind = "terminal"

    [panel."ann/git.status"]
    state = "..."

the panes are the layout module's numbered line, and the tab of each number is a [[tab]]
in that order: a document's view with its cursors (anchor line and column, then head), its
scroll and, when it is unsaved, its text as base64 and its file as it was then; a file an
extension's opener showed, by the opener's name; either is a preview when the next file
looked at was to take its tab; a terminal, which comes back as a new
shell in the project's folder; a canvas's command and its cells, each as the message that does it. focus
and docs are the places among the line's panes of the one with the keyboard and the one
documents open in. run and test name the run and the test the user chose, empty for none
of them. folders are those the project has after its first. a [panel] table is what an extension's view keeps, by the view's name.

nothing here knows the editor: the records are filled from it and given back to it by
resume. TOML, as the settings and extensions.lock are, so the toml dependency reads it,
typed and escaped, and a person can read what is kept.

Source: [`src/core/kept.mach`](../../../src/core/kept.mach)

Uses types from [`mide.text.buffer`](../text/buffer.md).

| Type | | |
| :--- | :--- | :--- |
| [`Tab`](#tab) | `rec` | one tab of the table |
| [`Panel`](#panel) | `rec` | what an extension's view keeps |
| [`Views`](#views) | `rec` | what the views with no tab of their own number keep |
| [`State`](#state) | `rec` | everything kept |

| Functions | |
| :--- | :--- |
| [`init`](#init) | an empty state |
| [`tab`](#tab-1) | an empty tab of a kind |
| [`tab_dnit`](#tab_dnit) | release a tab's text |
| [`dnit`](#dnit) | release everything a state holds |
| [`clamp`](#clamp) | hold a tab's place in a text that may be shorter than it was: every cursor and the first line shown are put at the nearest place there is |
| [`text`](#text) | the text of a state |
| [`parse_text`](#parse_text) | read a state's text |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `VERSION` | `i64` | `1` |  |
| `FILE` | `u8` | `0` | what a tab is |
| `TERMINAL` | `u8` | `1` |  |
| `CANVAS` | `u8` | `2` |  |

## Types

### Tab

```mach
pub rec Tab {
    kind:    u8;
    path:    str;
    opener:  str;
    title:   str;
    sels:    Vector[Sel];
    main:    usize;
    top:     usize;
    from:    usize;
    left:    i32;
    preview: bool;
    unsaved: bool;
    text:    Bytes;
    disk:    Stamp;
    run:     str;
    cells:   str;
}
```

one tab of the table

| Field | Type | |
| :--- | :--- | :--- |
| `kind` | `u8` | what it is |
| `path` | `str` | a document's file, or nil for one with none. owned |
| `opener` | `str` | the full name of the opener a file was shown by, or nil for a document. owned |
| `title` | `str` | a canvas's title, or a document's with no file. owned or nil |
| `sels` | `Vector[Sel]` | a document's selections |
| `main` | `usize` | which is the primary |
| `top` | `usize` | the first line shown |
| `from` | `usize` | an offset in it on the first row shown |
| `left` | `i32` | the first column shown |
| `preview` | `bool` | the next file looked at takes it |
| `unsaved` | `bool` | the document holds text not on disk, which text is |
| `text` | `Bytes` | that text, as its file would hold it |
| `disk` | `Stamp` | its file as it was when the text was kept |
| `run` | `str` | a canvas's command, as the message that asks for it, owned or nil |
| `cells` | `str` | what is drawn on a canvas, as the message that draws it, owned or nil |

### Panel

```mach
pub rec Panel {
    name:  str;
    state: str;
}
```

what an extension's view keeps

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | the view's name, owned |
| `state` | `str` | what it said to keep, owned |

### Views

```mach
pub rec Views {
    open:       Vector[str];
    settings:   str;
    extensions: str;
    filter:     str;
}
```

what the views with no tab of their own number keep

| Field | Type | |
| :--- | :--- | :--- |
| `open` | `Vector[str]` | the folders open in the file tree, owned |
| `settings` | `str` | what the settings view is narrowed to, owned or nil |
| `extensions` | `str` | what the extensions view is searched for, owned or nil |
| `filter` | `str` | the extensions view's filter by name, owned or nil |

### State

```mach
pub rec State {
    line:    str;
    focus:   usize;
    docs:    usize;
    run:     str;
    test:    str;
    folders: Vector[str];
    tabs:    Vector[Tab];
    views:   Views;
    panels:  Vector[Panel];
}
```

everything kept

| Field | Type | |
| :--- | :--- | :--- |
| `line` | `str` | the panes as a numbered line, owned |
| `focus` | `usize` | the place among its panes of the one with the keyboard |
| `docs` | `usize` | that of the one documents open in, or all ones for none |
| `run` | `str` | the name of the run chosen, empty for none, owned, or nil when none was chosen |
| `test` | `str` | that of the test chosen, the same |
| `folders` | `Vector[str]` | the folders after the first, owned |
| `tabs` | `Vector[Tab]` | the tab of each number |
| `views` | `Views` | what the other views keep |
| `panels` | `Vector[Panel]` | what extensions' views keep |

## Functions

### init

```mach
pub fun init(s: *State)
```

an empty state

### tab

```mach
pub fun tab(kind: u8) Tab
```

an empty tab of a kind

### tab_dnit

```mach
pub fun tab_dnit(t: *Tab)
```

release a tab's text

### dnit

```mach
pub fun dnit(s: *State)
```

release everything a state holds

### clamp

```mach
pub fun clamp(t: *Tab, b: *mide.text.buffer.Buffer)
```

hold a tab's place in a text that may be shorter than it was: every cursor and the first
line shown are put at the nearest place there is

### text

```mach
pub fun text(s: *State, out: *Bytes)
```

the text of a state

### parse_text

```mach
pub fun parse_text(text: *u8, n: usize, out: *State) bool
```

read a state's text

| Parameter | |
| :--- | :--- |
| `text` | its bytes |
| `n` | how many |
| `out` | receives the state, made empty first |
| **returns** | whether it is a state this editor reads: TOML, of a version it knows, with a layout |

