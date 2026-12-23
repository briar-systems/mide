[mide](../README.md) / [mcp](README.md) / **bridge**

# mide.mcp.bridge

mide mcp: the server an agent's client starts, which carries what it asks to a running editor
mide canvas: what a program that draws is joined to a canvas by

an editor has the terminal it is drawn on, so it cannot also be a server spoken to over its
input and output. this is that server: a small process the client starts, which speaks the
model context protocol on its own input and output, a json message a line, and carries each
call to an editor's socket and its answer back.

calls are carried one at a time, in the order they came, so one that follows from another
finds it done. a call that waits for as long as something takes is set apart: the ones
after it go on, and it is answered when it is done. so nothing here waits on one thing
alone: the client's input and each editor are read by threads, which wake this up.

it holds nothing between calls but the connections it has made. which editor a call goes
to is said by the call, or found from the folder this was started in, so it does not
matter which editors come and go while it runs. what tools there are is the table in tools.

a program that draws needs none of that. `mide canvas N` connects to the editor, says which
canvas, and from there is a pipe: the messages on its input go to the canvas, and what the
canvas answers and what the user does in it come out, a line each.

Source: [`src/mcp/bridge.mach`](../../../src/mcp/bridge.mach)

| Functions | |
| :--- | :--- |
| [`canvas`](#canvas) | join a program to a canvas, or have the editor run one as the program of it |
| [`run`](#run) | speak the protocol until the client closes this one's input |

---

## Functions

### canvas

```mach
pub fun canvas(name: str, which: str, argv: *str, n: usize) i64
```

join a program to a canvas, or have the editor run one as the program of it

with no command this is the program: the messages on its input are sent and what the
editor says comes out, the first line of it the size of the canvas. with a command the
editor is asked to run it as the program, in the directory and with the environment this
was started in, and this ends once it has said which canvas that is. what cannot be done
is said as an error and ends this.

| Parameter | |
| :--- | :--- |
| `name` | the canvas, as the editor names it, or "new" for one made for this |
| `which` | the editor's id, or nil for the one this folder is in |
| `argv` | the command, a program and its arguments, or nil for none |
| `n` | how many they are |
| **returns** | the process's exit code |

### run

```mach
pub fun run(version: str) i64
```

speak the protocol until the client closes this one's input

| Parameter | |
| :--- | :--- |
| `version` | mide's version, as the client is told |
| **returns** | the process's exit code |

