[mide](../README.md) / [core](README.md) / **choices**

# mide.core.choices

what an empty pane can be given to show, grouped and narrowed by a search

the choices are gathered fresh each time they are wanted, from the documents open, the
kinds of view and the panels filled now. listing orders them for the chooser: under a
heading per group while nothing is searched for, and best match first while something is.
mide keeps no recent files, so there is no group of them.

Source: [`src/core/choices.mach`](../../../src/core/choices.mach)

Uses types from [`mide.core.app`](app.md), [`mide.core.panels`](panels.md).

| Type | | |
| :--- | :--- | :--- |
| [`Group`](#group) | `def` | what a choice's group is |
| [`Act`](#act) | `tag` | what taking a choice does |
| [`Choice`](#choice) | `rec` | one thing a pane can show, its texts borrowed from where they are kept |
| [`Line`](#line) | `rec` | a row of the chooser: a heading, or a choice |

| Functions | |
| :--- | :--- |
| [`gather`](#gather) | gather every choice there is now, group by group |
| [`listing`](#listing) | the rows of the chooser: every choice under its group's heading while nothing is searched for, else the choices the search matches, the best first and equals in their order |
| [`first`](#first) | the first row at or after a row that is a choice, or out.len when none is |
| [`step`](#step) | the row a step of the arrow keys goes to from a row, headings passed over, staying put at either end |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `DOCUMENTS` | `Group` | `0` |  |
| `VIEWS` | `Group` | `1` |  |
| `PANELS` | `Group` | `2` |  |
| `GROUPS` | `usize` | `3` |  |
| `HEADINGS` | `[GROUPS]str` | `[GROUPS]str{...}` | what each group is headed, in the order of the groups |
| `NONE` | `usize` | `0 - 1` | no choice: a row that is a heading |

## Types

### Group

```mach
pub def Group: u8
```

what a choice's group is

### Act

```mach
pub tag Act: u8 {
    doc:     *Doc;
    command: str;
    kind:    mide.core.app.Kind;
    panel:   *mide.core.panels.Panel;
}
```

what taking a choice does

| Case | Payload | |
| :--- | :--- | :--- |
| `doc` | `*Doc` | show a document that is open |
| `command` | `str` | run a command, by its name, with the keyboard in the pane |
| `kind` | `mide.core.app.Kind` | show a kind of view |
| `panel` | `*mide.core.panels.Panel` | show a panel |

### Choice

```mach
pub rec Choice {
    group: Group;
    label: str;
    shows: str;
    note:  str;
    act:   Act;
}
```

one thing a pane can show, its texts borrowed from where they are kept

| Field | Type | |
| :--- | :--- | :--- |
| `group` | `Group` | the group it is listed under |
| `label` | `str` | what it is called, and what a search matches |
| `shows` | `str` | the command that shows it, whose key is shown beside it, or nil |
| `note` | `str` | a few words of what it is, or nil |
| `act` | `Act` | what taking it does |

### Line

```mach
pub rec Line {
    group:  Group;
    choice: usize;
}
```

a row of the chooser: a heading, or a choice

| Field | Type | |
| :--- | :--- | :--- |
| `group` | `Group` | the group a heading heads |
| `choice` | `usize` | the choice's place in the list, or NONE for a heading |

## Functions

### gather

```mach
pub fun gather(a: *App, out: *Vector[Choice])
```

gather every choice there is now, group by group

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `out` | receives them, emptied first |

### listing

```mach
pub fun listing(list: *Vector[Choice], f: *u8, n: usize, out: *Vector[Line])
```

the rows of the chooser: every choice under its group's heading while nothing is searched
for, else the choices the search matches, the best first and equals in their order

| Parameter | |
| :--- | :--- |
| `list` | the choices, group by group |
| `f` | the search |
| `n` | its length |
| `out` | receives the rows, emptied first |

### first

```mach
pub fun first(rows: *Vector[Line], from: usize) usize
```

the first row at or after a row that is a choice, or out.len when none is

### step

```mach
pub fun step(rows: *Vector[Line], at: usize, down: bool) usize
```

the row a step of the arrow keys goes to from a row, headings passed over, staying put at
either end

| Parameter | |
| :--- | :--- |
| `rows` | the rows |
| `at` | the row it is on |
| `down` | a step down, else up |
| **returns** | the row it goes to |

