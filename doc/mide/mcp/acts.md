[mide](../README.md) / [mcp](README.md) / **acts**

# mide.mcp.acts

what an agent does to the editor by name: run a command, show a file, change a document

a command asked for by name runs as a key bound to it would, under the same rule of
where it applies. a change to a document is one step that one undo takes back, moves no
cursor but to keep it on the text it was on, and reaches the language server whether
the document is shown or not.

Source: [`src/mcp/acts.mach`](../../../src/mcp/acts.mach)

Uses types from [`mide.base.js`](../base/js.md).

| Functions | |
| :--- | :--- |
| [`run`](#run), [`open`](#open), [`replace`](#replace), [`edit`](#edit), [`cursor`](#cursor), [`save`](#save), [`write`](#write) | |

---

## Functions

### run

```mach
pub fun run(a: *App, args: *mide.base.js.Value, k: *Ask)
```

### open

```mach
pub fun open(a: *App, args: *mide.base.js.Value, k: *Ask)
```

### replace

```mach
pub fun replace(a: *App, args: *mide.base.js.Value, k: *Ask)
```

### edit

```mach
pub fun edit(a: *App, args: *mide.base.js.Value, k: *Ask)
```

### cursor

```mach
pub fun cursor(a: *App, args: *mide.base.js.Value, k: *Ask)
```

### save

```mach
pub fun save(a: *App, args: *mide.base.js.Value, k: *Ask)
```

### write

```mach
pub fun write(a: *App, args: *mide.base.js.Value, k: *Ask)
```

