[mide](../README.md) / [core](README.md) / **filing**

# mide.core.filing

filing: making, renaming, moving and deleting files and folders from the file tree

each acts on the entry the tree's selection is on. a name is asked for with the prompt and
a deletion is asked about first, so each is in two halves: the command that asks, and
what the answer does. open documents follow a file that moved, and the tabs of one that
was deleted close unless they hold changes nothing else has.

Source: [`src/core/filing.mach`](../../../src/core/filing.mach)

| Functions | |
| :--- | :--- |
| [`follow`](#follow) | keep the tree's row on the file being worked on: it moves when that file changes and at no other time, so the tree is still the user's to go about in |
| [`create`](#create) | ask for the name of a new file or folder in the chosen folder |
| [`rename`](#rename) | ask where the chosen entry is to go: a new name, or a path to another folder |
| [`delete`](#delete) | ask whether the chosen entry is to be deleted |
| [`named`](#named) | act on a name the prompt was given for one of the questions asked here |
| [`agreed`](#agreed) | delete the entry asked about, after a yes |

---

## Functions

### follow

```mach
pub fun follow(a: *App, d: *Doc)
```

keep the tree's row on the file being worked on: it moves when that file changes and at
no other time, so the tree is still the user's to go about in

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `d` | the document being worked on, or nil |

### create

```mach
pub fun create(a: *App, arg: i64)
```

ask for the name of a new file or folder in the chosen folder

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `arg` | 1 for a folder |

### rename

```mach
pub fun rename(a: *App, arg: i64)
```

ask where the chosen entry is to go: a new name, or a path to another folder

### delete

```mach
pub fun delete(a: *App, arg: i64)
```

ask whether the chosen entry is to be deleted

### named

```mach
pub fun named(a: *App, kind: usize, text: str)
```

act on a name the prompt was given for one of the questions asked here

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `kind` | the question, a Q_ value |
| `text` | the name |

### agreed

```mach
pub fun agreed(a: *App)
```

delete the entry asked about, after a yes

