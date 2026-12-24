[mide](../README.md) / [ui](README.md) / **hints**

# mide.ui.hints

the key bar's hints: which keys are named where the keyboard is

a hint is a row: where it shows, and a command whose key it names or the name of a key a
widget reads itself. a command's key is read from the bindings as it is drawn, so one
bound anew shows as it is.

Source: [`src/ui/hints.mach`](../../../src/ui/hints.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Hint`](#hint) | `rec` | one hint on the key bar |

| Functions | |
| :--- | :--- |
| [`key`](#key) | append the name of a hint's key as it is read on the bar |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `AT_EDITOR` | `u8` | `0` | where a hint on the key bar applies |
| `AT_LIST` | `u8` | `1` | a list: the files, the outline, problems, the debugger |
| `AT_FIND` | `u8` | `2` | the find bar |
| `AT_TERM` | `u8` | `3` | a terminal or a running program, which take every key but these |
| `AT_EMPTY` | `u8` | `4` | a pane with nothing in it, whose chooser takes typing |
| `AT_PAUSED` | `u8` | `5` | a debugged program is stopped |
| `AT_RUNNING` | `u8` | `6` | something is running |
| `AT_MENU` | `u8` | `7` | a menu is open |
| `AT_SET` | `u8` | `8` | the settings view |
| `AT_FOLDED` | `u8` | `9` | a folded pane |
| `AT_FILES` | `u8` | `10` | the file tree |
| `AT_EXT` | `u8` | `11` | the extensions view |
| `AT_SEARCH` | `u8` | `12` | the extensions view's search |
| `AT_TASKS` | `u8` | `13` | the tasks view |
| `AT_PROJECTS` | `u8` | `15` | the projects view |
| `AT_VIEW` | `u8` | `14` | a view with nothing to type into, as a terminal whose program ended |
| `COUNT` | `usize` | `92` |  |
| `TABLE` | `[COUNT]Hint` | `[COUNT]Hint{...}` |  |

## Types

### Hint

```mach
pub rec Hint {
    at:      u8;
    command: str;
    key:     str;
    label:   str;
}
```

one hint on the key bar

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `u8` | where it shows, an AT_ value |
| `command` | `str` | the command whose key it names, so a key bound anew shows as it is |
| `key` | `str` | the key's name where there is no command, a key a widget reads itself |
| `label` | `str` | what it does, in a word or two |

## Functions

### key

```mach
pub fun key(a: *App, h: *Hint, out: *Bytes) bool
```

append the name of a hint's key as it is read on the bar

a command on an arrow stands for the four of its family, and is named for them all.

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `h` | the hint |
| `out` | receives the name |
| **returns** | whether it has a key |

