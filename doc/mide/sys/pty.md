[mide](../README.md) / [sys](README.md) / **pty**

# mide.sys.pty

a pseudo terminal: a child that believes it is on a terminal of its own

std has no pty, so this is the one module that goes below it, with an implementation a
system and a refusal where there is none. what a pty gives the terminal is the same on
every host: a handle its child's output is read from, which ends once the child has ended,
a way to write the child's input, its size, and the child itself, which the pty waits on
and stops, since only the host's own calls can reach a child started on a pty.

Source: [`src/sys/pty.mach`](../../../src/sys/pty.mach)

## Forwards

| Name | Kind | From | |
| :--- | :--- | :--- | :--- |
| `Pty` | `rec` | [`mide.sys.pty.linux.Pty`](pty/linux.md#pty), [`mide.sys.pty.darwin.Pty`](pty/darwin.md#pty), [`mide.sys.pty.windows.Pty`](pty/windows.md#pty) or [`mide.sys.pty.none.Pty`](pty/none.md#pty) | a pseudo terminal and the child on it |
| `SHELL` | `val` | [`mide.sys.pty.linux.SHELL`](pty/linux.md#constants), [`mide.sys.pty.darwin.SHELL`](pty/darwin.md#constants), [`mide.sys.pty.windows.SHELL`](pty/windows.md#constants) or [`mide.sys.pty.none.SHELL`](pty/none.md#constants) | the shell a terminal runs where none is named |
| `SHELL_VAR` | `val` | [`mide.sys.pty.linux.SHELL_VAR`](pty/linux.md#constants), [`mide.sys.pty.darwin.SHELL_VAR`](pty/darwin.md#constants), [`mide.sys.pty.windows.SHELL_VAR`](pty/windows.md#constants) or [`mide.sys.pty.none.SHELL_VAR`](pty/none.md#constants) | the variable that names the user's |
| `close` | `fun` | [`mide.sys.pty.linux.close`](pty/linux.md#close), [`mide.sys.pty.darwin.close`](pty/darwin.md#close), [`mide.sys.pty.windows.close`](pty/windows.md#close) or [`mide.sys.pty.none.close`](pty/none.md#close) | let go of what the pty holds once its child has ended, its output handle being the caller's |
| `ended` | `fun` | [`mide.sys.pty.linux.ended`](pty/linux.md#ended), [`mide.sys.pty.darwin.ended`](pty/darwin.md#ended), [`mide.sys.pty.windows.ended`](pty/windows.md#ended) or [`mide.sys.pty.none.ended`](pty/none.md#ended) | whether the child has ended |
| `lend` | `fun` | [`mide.sys.pty.linux.lend`](pty/linux.md#lend), [`mide.sys.pty.darwin.lend`](pty/darwin.md#lend), [`mide.sys.pty.windows.lend`](pty/windows.md#lend) or [`mide.sys.pty.none.lend`](pty/none.md#lend) | open a pseudo terminal with no child, for a program something else starts on it |
| `lent` | `fun` | [`mide.sys.pty.linux.lent`](pty/linux.md#lent), [`mide.sys.pty.darwin.lent`](pty/darwin.md#lent), [`mide.sys.pty.windows.lent`](pty/windows.md#lent) or [`mide.sys.pty.none.lent`](pty/none.md#lent) | whether the terminal was lent out, with no child of its own |
| `open` | `fun` | [`mide.sys.pty.linux.open`](pty/linux.md#open), [`mide.sys.pty.darwin.open`](pty/darwin.md#open), [`mide.sys.pty.windows.open`](pty/windows.md#open) or [`mide.sys.pty.none.open`](pty/none.md#open) | start a program on a new pseudo terminal |
| `output` | `fun` | [`mide.sys.pty.linux.output`](pty/linux.md#output), [`mide.sys.pty.darwin.output`](pty/darwin.md#output), [`mide.sys.pty.windows.output`](pty/windows.md#output) or [`mide.sys.pty.none.output`](pty/none.md#output) | the handle the child's output is read from, which the caller owns from here |
| `release` | `fun` | [`mide.sys.pty.linux.release`](pty/linux.md#release), [`mide.sys.pty.darwin.release`](pty/darwin.md#release), [`mide.sys.pty.windows.release`](pty/windows.md#release) or [`mide.sys.pty.none.release`](pty/none.md#release) | give back the end kept open for a terminal lent out |
| `resize` | `fun` | [`mide.sys.pty.linux.resize`](pty/linux.md#resize), [`mide.sys.pty.darwin.resize`](pty/darwin.md#resize), [`mide.sys.pty.windows.resize`](pty/windows.md#resize) or [`mide.sys.pty.none.resize`](pty/none.md#resize) | tell the terminal its size, which tells the child's foreground job |
| `stop` | `fun` | [`mide.sys.pty.linux.stop`](pty/linux.md#stop), [`mide.sys.pty.darwin.stop`](pty/darwin.md#stop), [`mide.sys.pty.windows.stop`](pty/windows.md#stop) or [`mide.sys.pty.none.stop`](pty/none.md#stop) | end the child and everything it started |
| `supported` | `fun` | [`mide.sys.pty.linux.supported`](pty/linux.md#supported), [`mide.sys.pty.darwin.supported`](pty/darwin.md#supported), [`mide.sys.pty.windows.supported`](pty/windows.md#supported) or [`mide.sys.pty.none.supported`](pty/none.md#supported) | whether this system has a pty |
| `write` | `fun` | [`mide.sys.pty.linux.write`](pty/linux.md#write), [`mide.sys.pty.darwin.write`](pty/darwin.md#write), [`mide.sys.pty.windows.write`](pty/windows.md#write) or [`mide.sys.pty.none.write`](pty/none.md#write) | write the child's input |

