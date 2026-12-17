[mide](../README.md) / [mcp](README.md) / **paint**

# mide.mcp.paint

what is done with a canvas: one is made, drawn in, asked what the user did in it, and given
a program

a canvas belongs to the tab that shows it and to no agent, so any agent draws in one by its
name, it outlives the agent that made it, and it ends when its tab is closed, by the user
as by an agent.

a program is whatever draws on a canvas of itself: a command the editor runs, or a client
of the door. a canvas has one at most, the last that joined it. whoever carries a program
asks whether its canvas is still its own, and ends the program when it is not: the canvas
was closed, another program joined it, or the user ended it.

Source: [`src/mcp/paint.mach`](../../../src/mcp/paint.mach)

Uses types from [`mide.base.js`](../base/js.md).

| Functions | |
| :--- | :--- |
| [`find`](#find) | the canvas of a name |
| [`open`](#open) | make a canvas and give it a tab |
| [`join`](#join) | make a program the one that draws on a canvas, in place of the one before it |
| [`mine`](#mine) | whether a program is still the one that draws on a canvas |
| [`part`](#part) | a program has ended: a canvas it still drew on says so, and the user is told |
| [`stop`](#stop) | end the program of a canvas as the user asks, which what carries it finds when it looks |
| [`again`](#again) | ask for the program of a canvas to be run again |
| [`wish`](#wish) | the next canvas whose program is to be run again, which is asked of it no longer |
| [`pass`](#pass) | after a frame: tell the program of each canvas the size of it, when it has just joined, or what the user did there |
| [`feed`](#feed) | do what a message says to a canvas, as a program that draws sends it |
| [`draw`](#draw), [`input`](#input) | |

---

## Functions

### find

```mach
pub fun find(a: *App, id: u64, leaf: *usize, tab: *usize) *Canvas
```

the canvas of a name

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `id` | the name |
| `leaf` | receives the pane it is in |
| `tab` | receives its tab there |
| **returns** | the canvas, or nil when there is none of that name |

### open

```mach
pub fun open(a: *App, leaf: usize) *Canvas
```

make a canvas and give it a tab

it is shown in its pane, unless the user is at work in that pane: it never takes the keyboard.

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `leaf` | the pane, or NONE for where one opens, beside the terminal |
| **returns** | the canvas |

### join

```mach
pub fun join(a: *App, id: u64, who: u64, tell: fun(*App, u64, *u8, usize), how: *u8, n: usize) bool
```

make a program the one that draws on a canvas, in place of the one before it

it is told the size of the canvas after the frame it joins in, and then what the user
does there: a canvas made in that frame has no size until it has been laid out.

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `id` | the canvas |
| `who` | the program |
| `tell` | what gives it the news |
| `how` | the command it is, as the message that asks for it, or nil for one the editor did not run, which it cannot run again |
| `n` | the length of that |
| **returns** | whether there is such a canvas |

### mine

```mach
pub fun mine(a: *App, id: u64, who: u64, tell: fun(*App, u64, *u8, usize)) bool
```

whether a program is still the one that draws on a canvas

### part

```mach
pub fun part(a: *App, who: u64, tell: fun(*App, u64, *u8, usize), code: i32)
```

a program has ended: a canvas it still drew on says so, and the user is told

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `who` | the program |
| `tell` | what gave it the news |
| `code` | what it exited with |

### stop

```mach
pub fun stop(a: *App, c: *Canvas) bool
```

end the program of a canvas as the user asks, which what carries it finds when it looks.
nothing is said of it, as it is of a program that ends of itself: the user knows

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `c` | the canvas, or nil |
| **returns** | whether one was running |

### again

```mach
pub fun again(a: *App, c: *Canvas) bool
```

ask for the program of a canvas to be run again

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `c` | the canvas |
| **returns** | whether it has one the editor ran, which is all it can run again |

### wish

```mach
pub fun wish(a: *App) *Canvas
```

the next canvas whose program is to be run again, which is asked of it no longer

### pass

```mach
pub fun pass(a: *App)
```

after a frame: tell the program of each canvas the size of it, when it has just joined,
or what the user did there

### feed

```mach
pub fun feed(a: *App, id: u64, v: *mide.base.js.Value, out: *Bytes) bool
```

do what a message says to a canvas, as a program that draws sends it

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `id` | the canvas |
| `v` | the message, as it was parsed |
| `out` | receives what it answers, a line each |
| **returns** | whether all of it was done |

### draw

```mach
pub fun draw(a: *App, args: *mide.base.js.Value, k: *Ask)
```

### input

```mach
pub fun input(a: *App, args: *mide.base.js.Value, k: *Ask)
```

