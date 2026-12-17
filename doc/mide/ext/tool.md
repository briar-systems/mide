[mide](../README.md) / [ext](README.md) / **tool**

# mide.ext.tool

extensions from the command line, with no editor: for whoever writes one, and for a
repository of them to check what it is sent

Source: [`src/ext/tool.mach`](../../../src/ext/tool.mach)

| Functions | |
| :--- | :--- |
| [`api`](#api) | write what a script can use of the editor to a folder, for a tool that reads scripts |
| [`check`](#check) | load an extension and say what it added |
| [`paint`](#paint) | load an extension and show how it colors a file: each line, and under it a letter for the class of each byte |
| [`test`](#test) | run an extension's tests: each script under test/ played on a stage, what the extension did set against the golden beside it, \<name>.out, and where they part said |

---

## Functions

### api

```mach
pub fun api(dir: str) i64
```

write what a script can use of the editor to a folder, for a tool that reads scripts

| Parameter | |
| :--- | :--- |
| `dir` | the folder |
| **returns** | 0 when it is written, 1 when not |

### check

```mach
pub fun check(dir: str) i64
```

load an extension and say what it added

| Parameter | |
| :--- | :--- |
| `dir` | its folder |
| **returns** | 0 when it loaded, 1 when not |

### paint

```mach
pub fun paint(dir: str, file: str) i64
```

load an extension and show how it colors a file: each line, and under it a letter for
the class of each byte

| Parameter | |
| :--- | :--- |
| `dir` | the extension's folder |
| `file` | the file |
| **returns** | 0 when the file is in a language of the extension, 1 when not |

### test

```mach
pub fun test(dir: str, write: bool) i64
```

run an extension's tests: each script under test/ played on a stage, what the extension
did set against the golden beside it, \<name>.out, and where they part said

| Parameter | |
| :--- | :--- |
| `dir` | the extension's folder |
| `write` | write what it did as each golden in place of setting them against it |
| **returns** | 0 when every test passed or was written, 1 when one did not or could not be run |

