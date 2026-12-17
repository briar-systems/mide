[mide](../README.md) / [ext](README.md) / **tool**

# mide.ext.tool

extensions from the command line, with no editor: for whoever writes one, and for a
repository of them to check what it is sent. mide is the whole of an extension's
toolchain, the mevl it embeds compiling, running and serving an editor its programs, so
none needs a mevl of its own

Source: [`src/ext/tool.mach`](../../../src/ext/tool.mach)

| Functions | |
| :--- | :--- |
| [`api`](#api) | write what a script can use of the editor to a folder, for a tool that reads scripts |
| [`run`](#run) | run a program of an extension with no editor, as its own tests are: loaded as the editor loads its main.mevl, its uses found in the folder of the extension it is in and mide.* what that extension is given, with a stage behind every mide.* it calls |
| [`lsp`](#lsp) | serve an editor the mevl language over stdin and stdout, the editor's own declarations of mide.* written where it finds them, as `mide ext api` writes them |
| [`check`](#check) | load an extension and say what it added |
| [`compile`](#compile) | compile an extension's program as the editor would load it, running none of it, and say each problem as the editor says it, by the file's path in the extension's folder |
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

### run

```mach
pub fun run(file: str) i64
```

run a program of an extension with no editor, as its own tests are: loaded as the editor
loads its main.mevl, its uses found in the folder of the extension it is in and mide.*
what that extension is given, with a stage behind every mide.* it calls

| Parameter | |
| :--- | :--- |
| `file` | the program's first file |
| **returns** | 0 when it ran to its end, 1 when it did not compile, load or run |

### lsp

```mach
pub fun lsp() i64
```

serve an editor the mevl language over stdin and stdout, the editor's own declarations of
mide.* written where it finds them, as `mide ext api` writes them

| Parameter | |
| :--- | :--- |
| **returns** | 0 once the editor asked to shut down and leave, 1 when it left another way or there is no folder to write the declarations to |

### check

```mach
pub fun check(dir: str) i64
```

load an extension and say what it added

| Parameter | |
| :--- | :--- |
| `dir` | its folder |
| **returns** | 0 when it loaded, 1 when not |

### compile

```mach
pub fun compile(dir: str) i64
```

compile an extension's program as the editor would load it, running none of it, and say
each problem as the editor says it, by the file's path in the extension's folder

| Parameter | |
| :--- | :--- |
| `dir` | its folder |
| **returns** | 0 when it compiles, 1 when not |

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

