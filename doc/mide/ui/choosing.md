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
| [`tool_line`](#tool_line) | the command line of the language's tool a task starts, as it is set, each word owned |
| [`set`](#set) | choose a task of the group by name, and keep the choice with the project |
| [`choose_task`](#choose_task) | choose a task in its own group, as the Tasks view does |
| [`keep`](#keep) | keep a task in a settings file: one offered or the language's in the project's own, or one from the project's own in the folder's, to share |
| [`begin_task`](#begin_task) | begin a new task in a settings file, as the Tasks view does |

---

## Functions

### declare

```mach
pub fun declare()
```

add the commands to the table, which cannot name them itself: they reach the prompt

### starts

```mach
pub fun starts(t: *Task, out: *Bytes)
```

append what a task starts, as a list says it

### from

```mach
pub fun from(t: *Task, out: *Bytes)
```

append where a task is from

### tool_line

```mach
pub fun tool_line(t: *Task, out: *Vector[str])
```

the command line of the language's tool a task starts, as it is set, each word owned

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
pub fun keep(a: *App, t: *Task, from: mide.core.config.Source)
```

keep a task in a settings file: one offered or the language's in the project's own, or one
from the project's own in the folder's, to share

### begin_task

```mach
pub fun begin_task(a: *App, from: mide.core.config.Source)
```

begin a new task in a settings file, as the Tasks view does

