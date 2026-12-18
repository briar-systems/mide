[mide](../README.md) / [ui](README.md) / **choosing**

# mide.ui.choosing

Run: Choose What Runs and Test: Choose the Tests: the task of the run or the test group
the user picks, kept with the project

each task is listed with what it starts and where it is from: a settings file, an extension
that offered it, or the language's own tools. a new one is begun in the project's own
settings or the folder's .mide.toml, one offered or the language's can be kept in the
project's own to change, and one from the project's own in the folder's, to share. a choice
in a folder that is not a project makes it one, so the choice is kept.

Source: [`src/ui/choosing.mach`](../../../src/ui/choosing.mach)

Uses types from [`mide.core.config`](../core/config.md).

| Functions | |
| :--- | :--- |
| [`declare`](#declare) | add the commands to the table, which cannot name them itself: they reach the prompt |
| [`starts`](#starts) | append what a task starts, as a list says it |
| [`from`](#from) | append where a task is from |
| [`tool_line`](#tool_line) | the command line of the language's tool a task starts, as it is set, each word owned: the tool of the language that made it, or of the project's for one a file names |
| [`set`](#set) | choose a task of the group by name, and keep the choice with the project |
| [`choose_task`](#choose_task) | choose a task in its own group, as the Tasks view does |
| [`keep`](#keep) | keep a task in a settings file: one offered or the language's in the project's own, or one from the project's own in the folder's, to share |
| [`share`](#share) | move a task from the project's own settings to the folder's .mide.toml, to share it |
| [`begin_task`](#begin_task) | begin a new task in a settings file, as the Tasks view does, leaving the file unshown |

---

## Functions

### declare

```mach
pub fun declare()
```

add the commands to the table, which cannot name them itself: they reach the prompt

### starts

```mach
pub fun starts(a: *App, t: *Task, out: *Bytes)
```

append what a task starts, as a list says it

### from

```mach
pub fun from(t: *Task, out: *Bytes)
```

append where a task is from

### tool_line

```mach
pub fun tool_line(a: *App, t: *Task, out: *Vector[str])
```

the command line of the language's tool a task starts, as it is set, each word owned: the
tool of the language that made it, or of the project's for one a file names

### set

```mach
pub fun set(a: *App, name: str)
```

choose a task of the group by name, and keep the choice with the project

### choose_task

```mach
pub fun choose_task(a: *App, t: *Task)
```

choose a task in its own group, as the Tasks view does

### keep

```mach
pub fun keep(a: *App, t: *Task, from: mide.core.config.Source, show: bool) bool
```

keep a task in a settings file: one offered or the language's in the project's own, or one
from the project's own in the folder's, to share

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `t` | the task |
| `from` | the file it goes in |
| `show` | the file is shown, the cursor on the task |
| **returns** | whether it was written |

### share

```mach
pub fun share(a: *App, t: *Task, show: bool)
```

move a task from the project's own settings to the folder's .mide.toml, to share it

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `t` | the task, from the project's own settings |
| `show` | the folder's file is shown, the cursor on the task |

### begin_task

```mach
pub fun begin_task(a: *App, from: mide.core.config.Source) str
```

begin a new task in a settings file, as the Tasks view does, leaving the file unshown

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `from` | which file |
| **returns** | its name, owned, or nil when it was not written |

