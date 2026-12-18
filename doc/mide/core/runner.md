[mide](../README.md) / [core](README.md) / **runner**

# mide.core.runner

what the editor runs: the tasks, as chains of what each needs, and the debugger

a chain is started for a group's chosen task: every task it needs first, each once, in an
order that runs each after what it needs, those with no order between them side by side.
tick moves each along once a frame: it starts a task once all it needs are done, or ready
for a background one, reads what each wrote for problems and for its ready text, and stops
starting more when one fails. a task whose problems are json records runs quietly, as a
build does, and every other in a terminal the Output view shows, the chosen task in the
run terminal. background tasks a chain left ready run on until they are stopped, for any
chain after that needs them.

Source: [`src/core/runner.mach`](../../../src/core/runner.mach)

Uses types from [`mide.core.tasks`](tasks.md).

| Functions | |
| :--- | :--- |
| [`language_now`](#language_now) | the place of the language whose tools the tasks start now, or language.NONE |
| [`list`](#list) | every task there is for what is shown |
| [`chained`](#chained) | whether a chain is under way, past the background tasks it left |
| [`begin`](#begin) | start a chain for a group's chosen task |
| [`begin_named`](#begin_named) | start a chain for a task by name, as the Tasks view does |
| [`debug_run`](#debug_run) | build, then run the chosen task under the debugger, or run on when it has stopped |
| [`stop`](#stop) | end whatever runs: every task, then the debugger, then the program |
| [`tick`](#tick) | move along everything that runs, once a frame |
| [`close`](#close) | end every child, as the editor closes |
| [`visit`](#visit) | the place a problem is at, shown: its file opened and the cursor on it |
| [`command`](#command), [`step`](#step), [`debug_do`](#debug_do) | |

---

## Functions

### language_now

```mach
pub fun language_now(a: *App) usize
```

the place of the language whose tools the tasks start now, or language.NONE

### list

```mach
pub fun list(a: *App) *Vector[Task]
```

every task there is for what is shown

### chained

```mach
pub fun chained(a: *App) bool
```

whether a chain is under way, past the background tasks it left

### begin

```mach
pub fun begin(a: *App, group: mide.core.tasks.Group, then: u8)
```

start a chain for a group's chosen task

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `group` | the group |
| `then` | what the chain is for, a THEN_ value: THEN_DEBUG starts the chosen task under the debugger |

### begin_named

```mach
pub fun begin_named(a: *App, name: str)
```

start a chain for a task by name, as the Tasks view does

### debug_run

```mach
pub fun debug_run(a: *App)
```

build, then run the chosen task under the debugger, or run on when it has stopped

### stop

```mach
pub fun stop(a: *App)
```

end whatever runs: every task, then the debugger, then the program

### tick

```mach
pub fun tick(a: *App)
```

move along everything that runs, once a frame

| Parameter | |
| :--- | :--- |
| `a` | the app |

### close

```mach
pub fun close(a: *App)
```

end every child, as the editor closes

### visit

```mach
pub fun visit(a: *App, at: usize)
```

the place a problem is at, shown: its file opened and the cursor on it

### command

```mach
pub fun command(a: *App, arg: i64)
```

### step

```mach
pub fun step(a: *App, arg: i64)
```

### debug_do

```mach
pub fun debug_do(a: *App, arg: i64)
```

