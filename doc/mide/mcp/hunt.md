[mide](../README.md) / [mcp](README.md) / **hunt**

# mide.mcp.hunt

the tools that look through the folder's files: for the ones of a name, and for text in them

a hunt is taken a little a frame, so neither a large folder nor a slow pattern holds the
editor up: its test reads directories and files, and looks through the lines of one, until
a few milliseconds are gone, and says it has more to do. a stretch of whole lines is the
least it does, so how much a pattern can take over one is bounded. a file that is open is looked at as the
editor held it when the hunt came to it, saved or not.

Source: [`src/mcp/hunt.mach`](../../../src/mcp/hunt.mach)

Uses types from [`mide.base.js`](../base/js.md).

| Functions | |
| :--- | :--- |
| [`list`](#list), [`search`](#search) | |

---

## Functions

### list

```mach
pub fun list(a: *App, args: *mide.base.js.Value, k: *Ask)
```

### search

```mach
pub fun search(a: *App, args: *mide.base.js.Value, k: *Ask)
```

