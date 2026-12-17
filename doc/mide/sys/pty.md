[mide](../README.md) / [sys](README.md) / **pty**

# mide.sys.pty

a pseudo terminal: a child that believes it is on a terminal of its own

std has no pty, so this is the one module that goes below it, with an implementation a
system and a refusal where there is none yet. the reading end of what open returns is an
ordinary handle, read like a pipe.

Source: [`src/sys/pty.mach`](../../../src/sys/pty.mach)

## Forwards

| Name | Kind | From | |
| :--- | :--- | :--- | :--- |
| `Pty` | `rec` | [`mide.sys.pty.linux.Pty`](pty/linux.md#pty) or [`mide.sys.pty.none.Pty`](pty/none.md#pty) | a pseudo terminal and the child on it |
| `folder` | `fun` | [`mide.sys.pty.linux.folder`](pty/linux.md#folder) or [`mide.sys.pty.none.folder`](pty/none.md#folder) | append the folder the child is in now, as the system says |
| `lend` | `fun` | [`mide.sys.pty.linux.lend`](pty/linux.md#lend) or [`mide.sys.pty.none.lend`](pty/none.md#lend) | open a pseudo terminal with no child, for a program something else starts on it |
| `open` | `fun` | [`mide.sys.pty.linux.open`](pty/linux.md#open) or [`mide.sys.pty.none.open`](pty/none.md#open) | start a program on a new pseudo terminal |
| `release` | `fun` | [`mide.sys.pty.linux.release`](pty/linux.md#release) or [`mide.sys.pty.none.release`](pty/none.md#release) | give back the end kept open for a terminal lent out |
| `resize` | `fun` | [`mide.sys.pty.linux.resize`](pty/linux.md#resize) or [`mide.sys.pty.none.resize`](pty/none.md#resize) | tell the terminal its size, which tells the child's foreground job |
| `supported` | `fun` | [`mide.sys.pty.linux.supported`](pty/linux.md#supported) or [`mide.sys.pty.none.supported`](pty/none.md#supported) | whether this system has a pty |

