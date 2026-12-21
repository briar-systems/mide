[mide](../../README.md) / [sys](../README.md) / **pty**

# mide.sys.pty

a pseudo terminal: a child that believes it is on a terminal of its own

std has no pty, so this is the one module that goes below it, with an implementation a
system and a refusal where there is none. what a pty gives the terminal is the same on
every host: a handle its child's output is read from, which ends once the child has ended,
a way to write the child's input, its size, and the child itself, which the pty waits on
and stops, since only the host's own calls can reach a child started on a pty.

The directory's root module is [`mide.sys.pty`](../pty.md).

| Module | |
| :--- | :--- |
| [`darwin`](darwin.md) | the macos pty: posix_openpt, and a child forked onto its other end |
| [`linux`](linux.md) | the linux pty: /dev/ptmx, and a child forked onto its other end |
| [`none`](none.md) | the pty of a system that has none: every open is refused |
| [`posix`](posix.md) | what the ptys of linux and macos share: a child that is its own process group, waited on and stopped through std, one handle for both directions, and the environment it gets |
| [`windows`](windows.md) | the windows pty: a pseudo console on two pipes, and a child created on it in a job |

