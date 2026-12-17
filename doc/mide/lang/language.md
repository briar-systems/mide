[mide](../README.md) / [lang](README.md) / **language**

# mide.lang.language

languages: what the editor knows of each kind of file

a language is data: the files that are in it, how its text is colored and indented, the
server that knows its code, the commands that build, run and test a project of it, and
the adapter that debugs one. the editor itself knows no language. each is added while it
runs, by an extension, and everything that treats one file unlike another reads it here.

Source: [`src/lang/language.mach`](../../../src/lang/language.mach)

Uses types from [`mide.text.syntax`](../text/syntax.md).

| Type | | |
| :--- | :--- | :--- |
| [`Arg`](#arg) | `rec` | one word of a tool's command line |
| [`Reader`](#reader) | `rec` | how the lines a tool writes are read for problems |
| [`Tool`](#tool) | `rec` | a tool: a program run on a project |
| [`Language`](#language) | `rec` | a language |

| Functions | |
| :--- | :--- |
| [`reader_init`](#reader_init), [`reader_free`](#reader_free) | |
| [`reader_copy`](#reader_copy) | a reader of its own for whoever reads with it after its language may have gone |
| [`tool_init`](#tool_init), [`tool_free`](#tool_free) | |
| [`make`](#make) | a language to fill in and add, in the place of one of that id that was taken away |
| [`seal`](#seal) | put a language that has been filled in to use |
| [`set`](#set) | set a text of a language, the old one released |
| [`drop`](#drop) | take away every language an owner added |
| [`count`](#count) | how many places there are for languages, some of them taken away |
| [`at`](#at) | a language by its place, or nil for none there now |
| [`find`](#find) | the place of the language with an id, or NONE |
| [`project`](#project) | the project a folder is in: the nearest folder at or above it that holds a root mark of some language |
| [`of`](#of) | the language of a file: by its whole name, then by the longest ending that is some language's, then by its first line |
| [`named`](#named) | the language a word names, as the word after a fence of code does: its id, then its id or its name in any case, then a file's whole name or an ending without its dot, as "rs" |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `usize` | `0 - 1` | no language: plain text |

## Variables

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `epoch` | `usize` | `0` | counts every change to the languages, so what was worked out from them is worked out again |

## Types

### Arg

```mach
pub rec Arg {
    text:  str;
    group: u16;
}
```

one word of a tool's command line

| Field | Type | |
| :--- | :--- | :--- |
| `text` | `str` | the word, which may have holes: {file}, {root}, {out}, {args}, {tty}, or the name of a setting of the language's extension |
| `group` | `u16` | 0, or the number of the group it is in, which is left out whole when a hole in any word of it comes out empty |

### Reader

```mach
pub rec Reader {
    lines:       Vector[str];
    json:        bool;
    when:        str;
    file:        str;
    line:        str;
    column:      str;
    end_line:    str;
    end_column:  str;
    level:       str;
    message:     str;
    code:        str;
    help:        str;
    manifest:    str;
    built_when:  str;
    built:       str;
    outputs:     str;
    output_name: str;
    output_path: str;
}
```

how the lines a tool writes are read for problems

| Field | Type | |
| :--- | :--- | :--- |
| `lines` | `Vector[str]` | patterns of a line that reports a problem, tried in order, as "{file}:{line}:{column}: {level}: {message}" |
| `json` | `bool` | each line is a json record, and what follows are paths into it, as "primary.file" or "spans[0].line" |
| `when` | `str` | a path, =, and the text there that makes a record a problem, or nil for every record |
| `help` | `str` | a list of texts said after the message, each in brackets |
| `manifest` | `str` | the file a problem that names none is about, as the project's own file |
| `built_when` | `str` | the same for the record that says what was built |
| `built` | `str` | where in that record the file it built is |
| `outputs` | `str` | where in that record a list of everything it built is, one item an output |
| `output_name` | `str` | where in an item the artifact it is is named |
| `output_path` | `str` | where in an item the file it is is |

### Tool

```mach
pub rec Tool {
    run:    Vector[Arg];
    reader: Reader;
}
```

a tool: a program run on a project

| Field | Type | |
| :--- | :--- | :--- |
| `run` | `Vector[Arg]` | its command line, empty for no such tool |
| `reader` | `Reader` | how what it writes is read |

### Language

```mach
pub rec Language {
    id:      str;
    name:    str;
    files:   Vector[str];
    firsts:  Vector[str];
    comment: str;
    tab:     i32;
    indent:  u8;
    syntax:  mide.text.syntax.Syntax;
    roots:   Vector[str];
    server:  Tool;
    speaks:  str;
    options: str;
    colors:  Vector[str];
    home:    str;
    build:   Tool;
    run:     Tool;
    test:    Tool;
    format:  Tool;
    debug:   Tool;
    owner:   u16;
    off:     bool;
}
```

a language

| Field | Type | |
| :--- | :--- | :--- |
| `id` | `str` | what settings and extensions call it |
| `name` | `str` | what the status bar calls it |
| `files` | `Vector[str]` | the files in it: an ending with its dot, as ".rs", or a whole name, as "Makefile" |
| `firsts` | `Vector[str]` | text the first line of a file in it holds, as "python" in a line that starts #! |
| `comment` | `str` | what starts a comment that runs to the end of a line, or nil |
| `tab` | `i32` | the width of a tab and of one indent in it, 0 for the editor's own |
| `indent` | `u8` | 1 to indent it with spaces, 2 with tabs, 0 as the editor is set |
| `syntax` | `mide.text.syntax.Syntax` | how it is colored |
| `roots` | `Vector[str]` | the files that mark the top folder of a project in it, as "Cargo.toml" |
| `server` | `Tool` | the command line of its language server, empty for none |
| `speaks` | `str` | what its server calls it, or nil for its id |
| `options` | `str` | what its server is handed as it starts, as json, or nil |
| `colors` | `Vector[str]` | what its server's kinds of name are colored as, each "kind=class", before the editor's own |
| `home` | `str` | the table of the settings file its tools' settings are in, or nil |
| `build` | `Tool` | builds a project in it, what it writes read for problems |
| `run` | `Tool` | runs one, in the run terminal |
| `test` | `Tool` | runs its tests, there too |
| `format` | `Tool` | reads a document on its input and writes it formatted |
| `debug` | `Tool` | the debug adapter for it, in place of the one the editor is set to use |
| `owner` | `u16` | the extension that added it |
| `off` | `bool` | its owner took it away. its place is kept, for its owner to give it back |

## Functions

### reader_init

```mach
pub fun reader_init(r: *Reader)
```

### reader_free

```mach
pub fun reader_free(r: *Reader)
```

### reader_copy

```mach
pub fun reader_copy(of: *Reader) Reader
```

a reader of its own for whoever reads with it after its language may have gone

### tool_init

```mach
pub fun tool_init(t: *Tool)
```

### tool_free

```mach
pub fun tool_free(t: *Tool)
```

### make

```mach
pub fun make(id: str, owner: u16) *Language
```

a language to fill in and add, in the place of one of that id that was taken away

| Parameter | |
| :--- | :--- |
| `id` | its id, copied |
| `owner` | the extension adding it |
| **returns** | the language, empty and not yet in use, or nil when another owner has one of that id |

### seal

```mach
pub fun seal(l: *Language)
```

put a language that has been filled in to use

### set

```mach
pub fun set(at: *str, text: str)
```

set a text of a language, the old one released

### drop

```mach
pub fun drop(owner: u16)
```

take away every language an owner added

### count

```mach
pub fun count() usize
```

how many places there are for languages, some of them taken away

### at

```mach
pub fun at(i: usize) *Language
```

a language by its place, or nil for none there now

### find

```mach
pub fun find(id: str) usize
```

the place of the language with an id, or NONE

### project

```mach
pub fun project(dir: str, lang: *usize, prefer: usize) str
```

the project a folder is in: the nearest folder at or above it that holds a root mark of
some language

where one folder holds the marks of several, as a Cargo.toml beside a package.json, the
project is of the language asked for when its mark is there, else of the first that
builds, else of the first.

| Parameter | |
| :--- | :--- |
| `dir` | the folder |
| `lang` | receives the place of the language whose mark was found |
| `prefer` | the language the project is rather of, or NONE |
| **returns** | the project's folder, owned by the caller, or nil when no folder above holds a mark |

### of

```mach
pub fun of(path: str, first: *u8, n: usize) usize
```

the language of a file: by its whole name, then by the longest ending that is some
language's, then by its first line

| Parameter | |
| :--- | :--- |
| `path` | the file's path, or nil |
| `first` | its first line, or nil |
| `n` | that line's length in bytes |
| **returns** | the language's place, or NONE for plain text |

### named

```mach
pub fun named(word: str) usize
```

the language a word names, as the word after a fence of code does: its id, then its id or
its name in any case, then a file's whole name or an ending without its dot, as "rs"

| Parameter | |
| :--- | :--- |
| `word` | the word |
| **returns** | the language's place, or NONE for none |

