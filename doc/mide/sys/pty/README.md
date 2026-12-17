[mide](../../README.md) / [sys](../README.md) / **pty**

# mide.sys.pty

a pseudo terminal: a child that believes it is on a terminal of its own

std has no pty, so this is the one module that goes below it, with an implementation a
system and a refusal where there is none yet. the reading end of what open returns is an
ordinary handle, read like a pipe.

The directory's root module is [`mide.sys.pty`](../pty.md).

| Module | |
| :--- | :--- |
| [`linux`](linux.md) | the linux pty: /dev/ptmx, and a child forked onto its other end |
| [`none`](none.md) | the pty of a system that has none here yet: every open is refused |

