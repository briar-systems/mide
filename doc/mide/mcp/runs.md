[mide](../README.md) / [mcp](README.md) / **runs**

# mide.mcp.runs

the commands the editor runs for an agent or for a canvas: each a child on pipes, what it
writes kept and shown as it comes

a run is nobody's terminal. its output is kept as the bytes they were, to be given back
whole whatever the width of a pane, and is written as it comes to a shell the user watches:
the one of the agent that asked, or of the name it gave, so that what two agents run is not
mixed. it has no input: what reads its input finds the end at once.

a run given a canvas is the program of that canvas. each line it writes that is a message
for a canvas is done to that one, and is no part of its output. what the user does in the
canvas, and what a message answers, come to its input as messages, a line each, written by
a thread so that a program that never reads them holds nothing up. its errors are kept
apart from what it writes, and are its output with every line that is not a message.

what a program of a canvas is comes as a message, whoever asks for it: sh, a command line
for the shell, or run, a program and its arguments, with dir, the directory it runs in,
and env, its environment, a list of name=value, each the editor's own when not said. the
canvas keeps the message, and its program is run again from that.

Source: [`src/mcp/runs.mach`](../../../src/mcp/runs.mach)

Uses types from [`mide.base.js`](../base/js.md).

| Functions | |
| :--- | :--- |
| [`live`](#live) | whether any run has not ended |
| [`tick`](#tick) | take in what the runs wrote since the last frame, and see which have ended |
| [`end`](#end) | end every run, as the editor closes or mcp is turned off |
| [`lasting`](#lasting) | a message that asks for the program of a canvas as a project keeps it: sh or run with dir, and not env, the environment it was asked from, which holds whatever the shell held |
| [`launch`](#launch) | run a command that draws on a canvas, as a client of the door asks |
| [`shell`](#shell) | |

---

## Functions

### live

```mach
pub fun live() bool
```

whether any run has not ended

### tick

```mach
pub fun tick(a: *App)
```

take in what the runs wrote since the last frame, and see which have ended

### end

```mach
pub fun end(a: *App)
```

end every run, as the editor closes or mcp is turned off

### lasting

```mach
pub fun lasting(how: *u8, n: usize, out: *Bytes)
```

a message that asks for the program of a canvas as a project keeps it: sh or run with dir,
and not env, the environment it was asked from, which holds whatever the shell held

| Parameter | |
| :--- | :--- |
| `how` | the message |
| `n` | its length |
| `out` | receives the message kept, or nothing when it asks for no program |

### launch

```mach
pub fun launch(a: *App, how: *u8, n: usize, canvas: u64, out: *Bytes)
```

run a command that draws on a canvas, as a client of the door asks

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `how` | the message that says what it is |
| `n` | its length |
| `canvas` | the canvas, or 0 to make one for it |
| `out` | receives the answer, a message: the canvas and the run, or why not |

### shell

```mach
pub fun shell(a: *App, args: *mide.base.js.Value, k: *Ask)
```

