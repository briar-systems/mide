[mide](../README.md) / [lang](README.md) / **code**

# mide.lang.code

what the language server makes possible, between its protocol and the editor

tick keeps the server running and told of the documents, and acts on what it sends: its
diagnostics become problems, and each answer does what its question was for. the rest
are the questions themselves, asked for the place the cursor is at.

Source: [`src/lang/code.mach`](../../../src/lang/code.mach)

Uses types from [`mide.lang.lsp`](lsp.md).

| Functions | |
| :--- | :--- |
| [`dismiss`](#dismiss) | close the completion popup |
| [`complete`](#complete) | ask for completions at the cursor |
| [`pick`](#pick) | take the highlighted row of the popup, as a press on it does |
| [`key`](#key) | give a key to the completion popup |
| [`edited`](#edited) | follow an edit to the shown document: keep completing while a word is being typed |
| [`moved`](#moved) | follow a move of the cursor that changed nothing |
| [`ask`](#ask) | ask one of the questions about the place the cursor is at |
| [`format`](#format) | format the shown document |
| [`word`](#word) | the word under the cursor, appended |
| [`go`](#go) | go to a place, remembering where the cursor was |
| [`back`](#back) | go back to where the cursor was before the last jump |
| [`visit`](#visit) | go to one of the places the prompt listed |
| [`apply`](#apply) | make a list of edits to a file, as one undo step |
| [`ask_for`](#ask_for) | ask the language server about a place for someone other than the user at the keys |
| [`answer_of`](#answer_of) | take the answer to a question asked from outside, once it has come |
| [`tick`](#tick) | keep the servers the open documents need running, and act on what each sent |

---

## Functions

### dismiss

```mach
pub fun dismiss(a: *App)
```

close the completion popup

### complete

```mach
pub fun complete(a: *App, asked: bool)
```

ask for completions at the cursor

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `asked` | the user asked, rather than the typing |

### pick

```mach
pub fun pick(a: *App, row: usize)
```

take the highlighted row of the popup, as a press on it does

### key

```mach
pub fun key(a: *App, k: loom.core.io.Key) bool
```

give a key to the completion popup

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `k` | the key |
| **returns** | whether the popup used it |

### edited

```mach
pub fun edited(a: *App)
```

follow an edit to the shown document: keep completing while a word is being typed

### moved

```mach
pub fun moved(a: *App)
```

follow a move of the cursor that changed nothing

### ask

```mach
pub fun ask(a: *App, what: mide.lang.lsp.What, text: str)
```

ask one of the questions about the place the cursor is at

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `what` | the question |
| `text` | the new name of a rename, else nil |

### format

```mach
pub fun format(a: *App, save: bool) bool
```

format the shown document

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `save` | write it to its file once it is formatted, and say nothing when nothing formats it |
| **returns** | whether a formatter or the server was asked |

### word

```mach
pub fun word(a: *App, out: *Bytes)
```

the word under the cursor, appended

### go

```mach
pub fun go(a: *App, path: str, at: Pos)
```

go to a place, remembering where the cursor was

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `path` | the file |
| `at` | the place in it |

### back

```mach
pub fun back(a: *App)
```

go back to where the cursor was before the last jump

### visit

```mach
pub fun visit(a: *App, at: usize)
```

go to one of the places the prompt listed

### apply

```mach
pub fun apply(a: *App, path: str, edits: *Vector[mide.lang.lsp.Edit]) usize
```

make a list of edits to a file, as one undo step

each edit changes only the lines that differ, so a server that answers with the whole
file rewritten moves only the cursors and breakpoints that are in what changed.

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `path` | the file, opened in a tab when it is not |
| `edits` | the edits, in any order, none overlapping |
| **returns** | how many were made |

### ask_for

```mach
pub fun ask_for(a: *App, what: mide.lang.lsp.What, d: *Doc, at: Pos) i64
```

ask the language server about a place for someone other than the user at the keys

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `what` | the question |
| `d` | the document |
| `at` | the place |
| **returns** | the number to take the answer by, or 0 when the server cannot be asked |

### answer_of

```mach
pub fun answer_of(tag: i64, out: *Bytes) bool
```

take the answer to a question asked from outside, once it has come

| Parameter | |
| :--- | :--- |
| `tag` | the question's number |
| `out` | receives the answer, or nil to abandon the question even if unanswered |
| **returns** | whether the question was taken |

### tick

```mach
pub fun tick(a: *App)
```

keep the servers the open documents need running, and act on what each sent

| Parameter | |
| :--- | :--- |
| `a` | the app |

