[mide](../README.md) / [ext](README.md) / **run**

# mide.ext.run

making the calls extensions' programs are owed

once a frame, before anything is drawn, the editor takes in what the programs wait on
and calls the functions they left, each for no longer than a moment. it is the one place
a program runs after it has loaded, so the editor is never in the middle of something of
its own, and a function may do anything the mide.* modules let it.

Source: [`src/ext/run.mach`](../../../src/ext/run.mach)

| Functions | |
| :--- | :--- |
| [`trim`](#trim) | keep what an extension said from growing without end, the oldest half going first |
| [`overdue`](#overdue) | let go of the calls a person made that waited past calls.HOLD_MS for what their gate owed, which never came: a bug of the editor's, said where the extension's failures are |
| [`frame`](#frame) | take in what programs wait on and make the calls that are owed |
| [`drain`](#drain) | make the calls that wait |
| [`due`](#due) | how long the editor may wait for input before something here is due, in milliseconds, or -1 for as long as it likes |

---

## Functions

### trim

```mach
pub fun trim(x: *Ext)
```

keep what an extension said from growing without end, the oldest half going first

### overdue

```mach
pub fun overdue(now: i64)
```

let go of the calls a person made that waited past calls.HOLD_MS for what their gate
owed, which never came: a bug of the editor's, said where the extension's failures are

| Parameter | |
| :--- | :--- |
| `now` | the time by clock, or a time past every call's to let go of all of them |

### frame

```mach
pub fun frame(a: *App)
```

take in what programs wait on and make the calls that are owed

| Parameter | |
| :--- | :--- |
| `a` | the app |

### drain

```mach
pub fun drain() bool
```

make the calls that wait

| Parameter | |
| :--- | :--- |
| **returns** | whether any were made |

### due

```mach
pub fun due() i64
```

how long the editor may wait for input before something here is due, in milliseconds,
or -1 for as long as it likes

