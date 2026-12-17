[mide](../README.md) / [lang](README.md) / **debug**

# mide.lang.debug

the debugger, between the adapter's protocol and the editor

breakpoints are the editor's and outlive a session. a session builds the project, runs
what it wrote under the adapter and follows the program: where it stops is shown in the
document, with the stack and the variables of the frame picked in the debug view.

Source: [`src/lang/debug.mach`](../../../src/lang/debug.mach)

Uses types from [`mide.lang.dap`](dap.md).

| Functions | |
| :--- | :--- |
| [`on`](#on) | whether a session is under way |
| [`lines`](#lines) | a file's breakpoint lines, appended |
| [`stopped`](#stopped) | the line of a file the picked frame is at, editor.NONE when it is elsewhere |
| [`toggle`](#toggle) | set a breakpoint on a line, or clear the one there |
| [`follow`](#follow) | keep a document's breakpoints on their lines as the text around them changes |
| [`ended`](#ended) | say what a program exited with, where it shows whether or not its output does |
| [`stop`](#stop) | end the session |
| [`program`](#program) | the program a project is run and debugged as: the one run.program names, under the project's folder, else what the build wrote |
| [`launch`](#launch) | run what the build wrote under the adapter |
| [`step`](#step) | run on, or step, from where the program stopped |
| [`pause`](#pause) | stop a running program where it is |
| [`count`](#count) | how many rows the debug view lists |
| [`pick`](#pick) | act on a row of the debug view: show a frame, or open or fold a variable |
| [`inspect`](#inspect) | ask what the word under the cursor is worth where the program stopped |
| [`tick`](#tick) | follow the adapter, once a frame |

---

## Functions

### on

```mach
pub fun on(a: *App) bool
```

whether a session is under way

### lines

```mach
pub fun lines(a: *App, path: str, out: *Vector[usize])
```

a file's breakpoint lines, appended

### stopped

```mach
pub fun stopped(a: *App, path: str) usize
```

the line of a file the picked frame is at, editor.NONE when it is elsewhere

### toggle

```mach
pub fun toggle(a: *App, d: *Doc, line: usize)
```

set a breakpoint on a line, or clear the one there

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `d` | the document |
| `line` | the line |

### follow

```mach
pub fun follow(a: *App, d: *Doc)
```

keep a document's breakpoints on their lines as the text around them changes

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `d` | the document, its changes not yet forgotten |

### ended

```mach
pub fun ended(a: *App, code: i64)
```

say what a program exited with, where it shows whether or not its output does

### stop

```mach
pub fun stop(a: *App)
```

end the session

### program

```mach
pub fun program(a: *App, root: str) str
```

the program a project is run and debugged as: the one run.program names, under the
project's folder, else what the build wrote

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `root` | the project's folder |
| **returns** | its path, good until this is asked again, or nil when there is none |

### launch

```mach
pub fun launch(a: *App, cwd: str)
```

run what the build wrote under the adapter

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `cwd` | the folder the program runs in |

### step

```mach
pub fun step(a: *App, what: mide.lang.dap.What)
```

run on, or step, from where the program stopped

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `what` | dap.CONTINUE, NEXT, STEP_IN or STEP_OUT |

### pause

```mach
pub fun pause(a: *App)
```

stop a running program where it is

### count

```mach
pub fun count(a: *App) usize
```

how many rows the debug view lists

### pick

```mach
pub fun pick(a: *App, row: usize)
```

act on a row of the debug view: show a frame, or open or fold a variable

### inspect

```mach
pub fun inspect(a: *App, text: str) bool
```

ask what the word under the cursor is worth where the program stopped

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `text` | the word |
| **returns** | whether the debugger was asked |

### tick

```mach
pub fun tick(a: *App)
```

follow the adapter, once a frame

| Parameter | |
| :--- | :--- |
| `a` | the app |

