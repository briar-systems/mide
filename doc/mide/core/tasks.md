[mide](../README.md) / [core](README.md) / **tasks**

# mide.core.tasks

what the editor runs: the compiler, the project's program, its tests and a shell

each of these is started here and watched by tick, which runs once a frame and moves
what the children wrote to where it is shown: the compiler's records into the problems,
a terminal's bytes onto its screen. what follows a child's end is decided here too.

Source: [`src/core/tasks.mach`](../../../src/core/tasks.mach)

| Functions | |
| :--- | :--- |
| [`compile`](#compile) | build what a run or the tests need first, then start them, or build alone |
| [`test`](#test) | run the project's tests, building first when the test chosen says to |
| [`debug_run`](#debug_run) | build, then run what was built under the debugger, or run on when it has stopped |
| [`stop`](#stop) | end whatever runs: the build, then the debugger, then the program |
| [`tick`](#tick) | move along everything that runs, once a frame |
| [`close`](#close) | end every child, as the editor closes |
| [`visit`](#visit) | the place a problem is at, shown: its file opened and the cursor on it |
| [`command`](#command), [`step`](#step), [`debug_do`](#debug_do) | |

---

## Functions

### compile

```mach
pub fun compile(a: *App, then: u8)
```

build what a run or the tests need first, then start them, or build alone

a run builds with the language's build unless it says to build nothing or names a build of
its own, and a language with no build goes straight to what follows.

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `then` | what follows when it succeeds, a THEN_ value |

### test

```mach
pub fun test(a: *App)
```

run the project's tests, building first when the test chosen says to

### debug_run

```mach
pub fun debug_run(a: *App)
```

build, then run what was built under the debugger, or run on when it has stopped

### stop

```mach
pub fun stop(a: *App)
```

end whatever runs: the build, then the debugger, then the program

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

