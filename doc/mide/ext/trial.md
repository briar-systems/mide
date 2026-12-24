[mide](../README.md) / [ext](README.md) / **trial**

# mide.ext.trial

the test scripts `mide ext test` runs, and how what an extension did is set against
what it should have done

a script is lines, each a word and what it takes. blank lines and lines that begin with #
are passed over. a word is plain, or in double quotes with \\" \\\\ \\n \\t \\r and \\xNN
escapes, which is how a word with a blank in it is written.

  program \<word>...  a fixture: when the extension starts a program with exactly these
                     words it is not run, and writes and ends as the lines after say:
  out \<text>         a line it writes, the rest of the line and a line's end. a quoted
                     word in place of the text is written as its bytes are, \\0 and \\xNN
                     among them, and no line's end after
  err \<text>         a line it writes to its error stream, or a quoted word
  code \<n>           the status it ends with, 0 when none is given
  file \<path> [\<hex>] a fixture: a file the extension reads with mide.file, or one an
                     opener takes, holds the bytes the hex digits give, or a quoted
                     word's bytes as they are, and then the | lines after. one that holds
                     a NUL is binary
  state \<view> \<text> a fixture: what a view kept when the project was last left, handed
                     to its restore

  set \<key> = \<value>  a setting of the extension, as a line of its table in the settings
                       file. those before any other step are the file as the editor
                       starts, and one after is a change to it
  run \<command>        run a command, as its key would
  open \<path>          open a file, the lines after that begin with | its text. one an
                       opener takes opens in the view it is handed
  scroll \<view> \<from> \<n>  the rows of a view filled on demand from an index, counted
                       from 1, are on screen, as many as n
  move \<view> \<index> [\<stop>]  put the cursor on a row by its index, counted from 1, and
                       a stop of it, as the keys would
  cursor \<page> \<line> [\<column>]  put the cursor of a page the extension showed on a line
                       and a column, counted from 1, the page taking the keyboard, so
                       editor.line and a command at the page see it
  fold \<view> \<id>     fold or open the heading of an id
  pick \<view> \<id>     choose the row of an id in a view's detail
  press \<view> \<label> press a button of a view's detail
  write                answer what was asked for with lines: the | lines after
  save \<path>          save a file, the lines after that begin with | its text when given
  close \<path>         close a file
  choose \<view> \<id>   choose the row of an id in a view, as enter would
  hide \<view>          take a view off the screen
  answer [\<text>]      answer what the extension asked: the text typed, the id picked,
                       or a yes
  dismiss              back out of what it asked
  wait \<seconds>       let the time pass, each timer called as it falls due
  change \<path>        a path it watches changed on disk
  join \<folder>        a folder is added to the project after those it has. a file opened in
                       it has it be the one worked in
  leave \<folder>       a folder joined is taken out again
  edit \<path>          the text of an open file becomes the | lines after, unsaved, as
                       typing would make it
  resize \<view> \<cells>  a view is drawn at a width: the cells its rows have. a view on
                       screen is drawn 80 wide until a resize says otherwise
  resize_detail \<view> \<cells>  its detail is, as one on screen is 60 wide until then
  | \<text>             a line of the text of the open or save before it

Source: [`src/ext/trial.mach`](../../../src/ext/trial.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Act`](#act) | `def` | what a step does |
| [`Step`](#step) | `rec` | one step of a script |
| [`Program`](#program) | `rec` | a program the extension may start, and what it does in place of running |
| [`File`](#file) | `rec` | a file the extension reads, and what it holds |
| [`Trial`](#trial) | `rec` | a script: its program and file fixtures, what views kept, each a view's name and its text, and its steps |

| Functions | |
| :--- | :--- |
| [`quote`](#quote) | write a word so that words reads it back as it is: plain when it can be, else quoted |
| [`quote_z`](#quote_z) | write a text that ends at its 0 as a word |
| [`words`](#words) | read the words of a line |
| [`words_free`](#words_free) | let go of words |
| [`empty`](#empty) | a script with nothing in it |
| [`free`](#free) | let go of a script |
| [`integer`](#integer) | a whole number, as -1 or 2, put in out, false when it is none |
| [`parse`](#parse) | read a script |
| [`diff`](#diff) | set what an extension did against what it should have, line by line, a line's end written \\r\\n being the same as one written \\n |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `SET` | `Act` | `0` |  |
| `RUN` | `Act` | `1` |  |
| `OPEN` | `Act` | `2` |  |
| `SAVE` | `Act` | `3` |  |
| `CLOSE` | `Act` | `4` |  |
| `CHOOSE` | `Act` | `5` |  |
| `HIDE` | `Act` | `6` |  |
| `ANSWER` | `Act` | `7` |  |
| `DISMISS` | `Act` | `8` |  |
| `WAIT` | `Act` | `9` |  |
| `CHANGE` | `Act` | `10` |  |
| `SCROLL` | `Act` | `11` |  |
| `MOVE` | `Act` | `12` |  |
| `FOLD` | `Act` | `13` |  |
| `PICK` | `Act` | `14` |  |
| `PRESS` | `Act` | `15` |  |
| `WRITE` | `Act` | `16` |  |
| `CURSOR` | `Act` | `17` |  |
| `EDIT` | `Act` | `18` |  |
| `RESIZE` | `Act` | `19` |  |
| `RESIZE_DETAIL` | `Act` | `20` |  |
| `JOIN` | `Act` | `21` |  |
| `LEAVE` | `Act` | `22` |  |

## Types

### Act

```mach
pub def Act: u8
```

what a step does

### Step

```mach
pub rec Step {
    act:  Act;
    line: usize;
    said: str;
    a:    str;
    b:    str;
    c:    str;
    ms:   i64;
    text: Bytes;
    has:  bool;
}
```

one step of a script

| Field | Type | |
| :--- | :--- | :--- |
| `act` | `Act` | what it does |
| `line` | `usize` | the line it is on, from 1 |
| `said` | `str` | the line as written, owned |
| `a` | `str` | its first word, or for set and answer the rest of the line, owned, "" for none |
| `b` | `str` | its second word, owned, "" for none |
| `c` | `str` | its third word, owned, "" for none |
| `ms` | `i64` | for wait, the milliseconds |
| `text` | `Bytes` | for open and save, the text the \| lines give |
| `has` | `bool` | the \| lines give a text |

### Program

```mach
pub rec Program {
    argv: Vector[str];
    out:  Bytes;
    errs: Bytes;
    code: i64;
}
```

a program the extension may start, and what it does in place of running

| Field | Type | |
| :--- | :--- | :--- |
| `argv` | `Vector[str]` | its words, owned |
| `out` | `Bytes` | what it writes |
| `errs` | `Bytes` | what it writes to its error stream |
| `code` | `i64` | the status it ends with |

### File

```mach
pub rec File {
    path: str;
    data: Bytes;
}
```

a file the extension reads, and what it holds

| Field | Type | |
| :--- | :--- | :--- |
| `path` | `str` | where it is, as the script says it, owned |
| `data` | `Bytes` | what it holds |

### Trial

```mach
pub rec Trial {
    programs: Vector[Program];
    steps:    Vector[Step];
    files:    Vector[File];
    states:   Vector[File];
}
```

a script: its program and file fixtures, what views kept, each a view's name and its text,
and its steps

## Functions

### quote

```mach
pub fun quote(s: *u8, n: usize, out: *Bytes)
```

write a word so that words reads it back as it is: plain when it can be, else quoted

### quote_z

```mach
pub fun quote_z(s: str, out: *Bytes)
```

write a text that ends at its 0 as a word

### words

```mach
pub fun words(s: *u8, n: usize, out: *Vector[str]) bool
```

read the words of a line

| Parameter | |
| :--- | :--- |
| `s` | the line |
| `n` | its length |
| `out` | receives each word, owned |
| **returns** | whether the line is words, a quote left open or a bad escape not |

### words_free

```mach
pub fun words_free(v: *Vector[str])
```

let go of words

### empty

```mach
pub fun empty() Trial
```

a script with nothing in it

### free

```mach
pub fun free(t: *Trial)
```

let go of a script

### integer

```mach
pub fun integer(s: str, out: *i64) bool
```

a whole number, as -1 or 2, put in out, false when it is none

### parse

```mach
pub fun parse(src: *u8, n: usize, name: str, out: *Trial, why: *Bytes) bool
```

read a script

| Parameter | |
| :--- | :--- |
| `src` | its text |
| `n` | its length |
| `name` | what it is called in what is said of it |
| `out` | receives it, to be let go with free whether or not it was read |
| `why` | receives why it is wrong |
| **returns** | whether it was read |

### diff

```mach
pub fun diff(want: *u8, wn: usize, got: *u8, gn: usize, out: *Bytes) bool
```

set what an extension did against what it should have, line by line, a line's end
written \\r\\n being the same as one written \\n

| Parameter | |
| :--- | :--- |
| `want` | what it should have done |
| `wn` | its length |
| `got` | what it did |
| `gn` | its length |
| `out` | receives where they differ, as a unified diff with no header, nothing when they are the same |
| **returns** | whether they are the same |

