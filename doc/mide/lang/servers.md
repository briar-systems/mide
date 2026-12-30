[mide](../README.md) / [lang](README.md) / **servers**

# mide.lang.servers

language servers: which one reads which document

a language names the command line of its server and the files that mark the top of a
project in it. a server is started for each command line and project there is a document
of, so two languages with one server share it, and a file of another project gets a
server of its own. a document is read by one server at a time.

Source: [`src/lang/servers.mach`](../../../src/lang/servers.mach)

Uses types from [`mide.lang.lsp`](lsp.md).

| Functions | |
| :--- | :--- |
| [`root_of`](#root_of) | the folder a file's project starts at: the nearest at or above it that holds one of its language's root marks, else the folder of the window it is in |
| [`of`](#of) | the server that reads a document, started when there was none, or nil |
| [`sync`](#sync) | bring a document's server up to date with it |
| [`saved`](#saved) | tell a document's server it reached the disk |
| [`closed`](#closed) | tell a document's server it was closed, or is about to be another file |
| [`tend`](#tend) | retire unused servers after tab changes have settled, never inside a reply |
| [`stop`](#stop) | end every server |
| [`again`](#again) | end every server and start what the open documents need again, as after a change to what the languages say of their servers |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `usize` | `0 - 1` |  |

## Functions

### root_of

```mach
pub fun root_of(a: *App, l: *Language, path: str) str
```

the folder a file's project starts at: the nearest at or above it that holds one of its
language's root marks, else the folder of the window it is in

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `l` | the file's language |
| `path` | the file |
| **returns** | the folder, owned by the caller |

### of

```mach
pub fun of(a: *App, d: *Doc) *mide.lang.lsp.Server
```

the server that reads a document, started when there was none, or nil

### sync

```mach
pub fun sync(a: *App, d: *Doc)
```

bring a document's server up to date with it

### saved

```mach
pub fun saved(a: *App, d: *Doc)
```

tell a document's server it reached the disk

### closed

```mach
pub fun closed(a: *App, d: *Doc)
```

tell a document's server it was closed, or is about to be another file

### tend

```mach
pub fun tend(a: *App, now: i64)
```

retire unused servers after tab changes have settled, never inside a reply.
a missing root releases the process, not the user's documents.

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `now` | time in milliseconds on the clock that only runs forward |

### stop

```mach
pub fun stop(a: *App)
```

end every server

### again

```mach
pub fun again(a: *App)
```

end every server and start what the open documents need again, as after a change to
what the languages say of their servers

