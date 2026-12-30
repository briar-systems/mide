[mide](../README.md) / [text](README.md) / **doc**

# mide.text.doc

a document: a buffer with its history, the views onto it and where it lives on disk

every change goes through edit, the buffer's replace wrapped once: it records the undo
step, moves every selection to follow the text, and queues the change for the language
server. several cursors need nothing more than that, since each one's edit moves the rest.

a view is one place the document is shown: its selections and how far it is scrolled. a
document shown in two panes has two, and every cursor operation goes through v, the view
acting on it, while an edit moves the selections of them all.

a selection is an anchor and a head, the head being the cursor. they are kept in order of
position with none overlapping, and the last one made is the primary, the one the view
keeps on screen.

Source: [`src/text/doc.mach`](../../../src/text/doc.mach)

Uses types from [`mide.sys.watch`](../sys/watch.md), [`mide.text.syntax`](syntax.md).

| Type | | |
| :--- | :--- | :--- |
| [`Sel`](#sel) | `rec` | one selection |
| [`Change`](#change) | `rec` | one replace, as the language server is told of it |
| [`Kind`](#kind) | `def` | what kind of edit the last group was, so typing runs together into one undo step |
| [`View`](#view) | `rec` | one place a document is shown |
| [`Stamp`](#stamp) | `rec` | a file as it was on disk at some moment |
| [`Doc`](#doc) | `rec` | a document |
| [`Tok`](#tok) | `rec` | a run of a line that a language server named |

| Functions | |
| :--- | :--- |
| [`view`](#view-1) | another view of a document, starting where the acting one is |
| [`unview`](#unview) | take a view away, which is never the document's last |
| [`guest`](#guest) | a view no pane shows, for another at work in the document, with one cursor at its start |
| [`unguest`](#unguest) | take a guest's view away |
| [`init`](#init) | an empty document with one cursor at its start |
| [`forget`](#forget) | forget every step taken, so there is nothing to undo |
| [`changes_clear`](#changes_clear) | forget the queued changes, once everything that follows the document has read them |
| [`speak`](#speak) | say what language a document is in |
| [`unnamed`](#unnamed) | forget what a language server named, as when another server reads the document |
| [`named`](#named) | color a line's bytes by what a server named on it, over what the scanner made of them |
| [`state_at`](#state_at) | the state the scanner starts a line in |
| [`free`](#free) | release everything the document holds |
| [`dirty`](#dirty) | whether the text differs from what is on disk |
| [`lo`](#lo) | the start of a selection |
| [`hi`](#hi) | the end of a selection |
| [`empty`](#empty) | whether a selection covers no text |
| [`primary`](#primary) | the primary selection |
| [`edit`](#edit) | replace the text between two positions, the one way a document changes |
| [`group`](#group) | start a new undo group, unless this edit continues the last one |
| [`settle`](#settle) | end the current group, as a cursor move does |
| [`place`](#place) | put one cursor at a position |
| [`tidy`](#tidy) | keep the selections in order with none overlapping, the primary followed through |
| [`insert`](#insert) | replace every selection with some text, each cursor left after its own copy |
| [`undo`](#undo) | take back the last group of edits |
| [`redo`](#redo) | put back the last group undo took |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `OTHER` | `Kind` | `0` |  |
| `TYPE` | `Kind` | `1` |  |
| `DELETE` | `Kind` | `2` |  |

## Types

### Sel

```mach
pub rec Sel {
    anchor: Pos;
    head:   Pos;
    want:   i32;
}
```

one selection

| Field | Type | |
| :--- | :--- | :--- |
| `anchor` | `Pos` | where it was started |
| `head` | `Pos` | the cursor, where it ends |
| `want` | `i32` | the display column the cursor returns to as it moves between lines, -1 for its own |

### Change

```mach
pub rec Change {
    from:  Pos;
    to:    Pos;
    wfrom: usize;
    wto:   usize;
    text:  Bytes;
}
```

one replace, as the language server is told of it

| Field | Type | |
| :--- | :--- | :--- |
| `from` | `Pos` | where the range started, before the edit |
| `to` | `Pos` | where it ended, before the edit |
| `wfrom` | `usize` | the column it started at as utf-16 counts it, for a server that does |
| `wto` | `usize` | the column it ended at, counted so |
| `text` | `Bytes` | what replaced it |

### Kind

```mach
pub def Kind: u8
```

what kind of edit the last group was, so typing runs together into one undo step

### View

```mach
pub rec View {
    doc:    *Doc;
    sels:   Vector[Sel];
    main:   usize;
    top:    usize;
    from:   usize;
    left:   i32;
    wrap:   i32;
    shown:  Pos;
    jumped: bool;
    seek:   Pos;
    sought: bool;
}
```

one place a document is shown

| Field | Type | |
| :--- | :--- | :--- |
| `doc` | `*Doc` | the document |
| `sels` | `Vector[Sel]` | the selections, in order of position |
| `main` | `usize` | the primary selection's index |
| `top` | `usize` | the first line shown |
| `from` | `usize` | an offset in that line on the first row shown, past 0 where a wrapped line is scrolled into |
| `left` | `i32` | the first display column shown, 0 while its text is wrapped |
| `wrap` | `i32` | the columns its text was last wrapped at, 0 when it was not |
| `shown` | `Pos` | where the primary cursor was when the view last scrolled to it |
| `jumped` | `bool` | the cursor was sent somewhere far, so the view scrolls to it even if it did not move |
| `seek` | `Pos` | a place that is not its cursor, to scroll to when it is next drawn |
| `sought` | `bool` | there is such a place |

### Stamp

```mach
pub rec Stamp {
    there: bool;
    size:  usize;
    sec:   i64;
    nsec:  i64;
}
```

a file as it was on disk at some moment

| Field | Type | |
| :--- | :--- | :--- |
| `there` | `bool` | it was there |
| `size` | `usize` | its bytes |
| `sec` | `i64` | when it was last written, in seconds |
| `nsec` | `i64` | and the nanoseconds past them |

### Doc

```mach
pub rec Doc {
    id:      u64;
    buf:     Buffer;
    path:    str;
    title:   str;
    page:    str;
    like:    str;
    lang_id: str;
    fixed:   bool;
    views:   Vector[*View];
    guests:  Vector[*View];
    by:      *View;
    v:       *View;
    undo:    Vector[Step];
    redo:    Vector[Step];
    group:   u64;
    kind:    Kind;
    rev:     u64;
    saved:   u64;
    disk:    Stamp;
    stale:   bool;
    look:    *mide.sys.watch.Look;
    lang:    usize;
    respoke: bool;
    asking:  usize;
    retry:   bool;
    served:  usize;
    syn:     *mide.text.syntax.Syntax;
    states:  Vector[mide.text.syntax.State];
    stated:  usize;
    version: i64;
    theirs:  bool;
    told:    bool;
    changes: Vector[Change];
    synced:  bool;
    sent:    usize;
    toks:    Vector[Tok];
    tok_of:  i64;
    tok_ask: i64;
    tok_id:  i64;
}
```

a document

| Field | Type | |
| :--- | :--- | :--- |
| `id` | `u64` | its name for as long as the editor runs, which no other document is given after it |
| `buf` | `Buffer` | the text |
| `path` | `str` | the file it is saved to, owned, or nil for one never saved |
| `title` | `str` | what one with no file is called, owned, or nil for no name of its own |
| `page` | `str` | which page of an extension it is, owned, or nil for a document that is none |
| `like` | `str` | a file's name its language is found by while it has no file, owned, or nil |
| `lang_id` | `str` | the id of the language it is in while it has no file, before like, owned, or nil |
| `fixed` | `bool` | it is shown to be read, and takes no change |
| `views` | `Vector[*View]` | the places it is shown, never none |
| `guests` | `Vector[*View]` | the views no pane shows, of others at work in it, which keep to its text as those do |
| `by` | `*View` | the view a change is made through when it is not the acting one, as a guest's is, or nil |
| `v` | `*View` | the view acting on it |
| `undo` | `Vector[Step]` | the steps taken |
| `redo` | `Vector[Step]` | the steps undone |
| `group` | `u64` | the current undo group |
| `kind` | `Kind` | what the current group does |
| `rev` | `u64` | the revision: which text this is, among those undo and redo reach |
| `saved` | `u64` | the revision on disk |
| `disk` | `Stamp` | its file as it was when the two last matched, read or written |
| `stale` | `bool` | the file changed since, under changes here that were not saved |
| `look` | `*mide.sys.watch.Look` | the watch on its file, which says when to compare the two again, or nil with no path |
| `lang` | `usize` | the place of its language among the languages, or all ones for plain text |
| `respoke` | `bool` | its language or its path changed, and whoever serves its language is to look again |
| `asking` | `usize` | how many outside questions need the language server even without a tab |
| `retry` | `bool` | its server must wait for a missing directory |
| `served` | `usize` | the place of the language server that reads it, or all ones for none |
| `syn` | `*mide.text.syntax.Syntax` | how its language is colored, or nil |
| `states` | `Vector[mide.text.syntax.State]` | the state the scanner starts each line in, known for the lines before stated |
| `stated` | `usize` | how many lines' states are known, the first always |
| `version` | `i64` | rises with every edit, for the language server and for agents. a document starts past every version one that was closed had, so no file is ever at one version twice |
| `theirs` | `bool` | the last change made to it was another's, through a guest's view |
| `told` | `bool` | an agent was told of its text, and may ask to change it by the version it has |
| `changes` | `Vector[Change]` | the edits the language server has not been told of |
| `synced` | `bool` | the language server has the document open |
| `sent` | `usize` | how many of the queued changes the language server has been told |

### Tok

```mach
pub rec Tok {
    line:  u32;
    col:   u32;
    len:   u32;
    class: mide.text.syntax.Class;
}
```

a run of a line that a language server named

| Field | Type | |
| :--- | :--- | :--- |
| `line` | `u32` | the line it is on |
| `col` | `u32` | the byte it starts at |
| `len` | `u32` | how many bytes it is |
| `class` | `mide.text.syntax.Class` | what it is colored as |

## Functions

### view

```mach
pub fun view(d: *Doc) *View
```

another view of a document, starting where the acting one is

| Parameter | |
| :--- | :--- |
| `d` | the document |
| **returns** | the view, which the document owns |

### unview

```mach
pub fun unview(d: *Doc, v: *View)
```

take a view away, which is never the document's last

### guest

```mach
pub fun guest(d: *Doc) *View
```

a view no pane shows, for another at work in the document, with one cursor at its start

| Parameter | |
| :--- | :--- |
| `d` | the document |
| **returns** | the view, which the document owns |

### unguest

```mach
pub fun unguest(d: *Doc, v: *View)
```

take a guest's view away

### init

```mach
pub fun init(d: *Doc)
```

an empty document with one cursor at its start

### forget

```mach
pub fun forget(d: *Doc)
```

forget every step taken, so there is nothing to undo

### changes_clear

```mach
pub fun changes_clear(d: *Doc)
```

forget the queued changes, once everything that follows the document has read them

### speak

```mach
pub fun speak(d: *Doc, lang: usize, syn: *mide.text.syntax.Syntax)
```

say what language a document is in

| Parameter | |
| :--- | :--- |
| `lang` | the language's place, or all ones for plain text |
| `syn` | how it is colored, or nil |

### unnamed

```mach
pub fun unnamed(d: *Doc)
```

forget what a language server named, as when another server reads the document

### named

```mach
pub fun named(d: *Doc, line: usize, classes: *u8, n: usize)
```

color a line's bytes by what a server named on it, over what the scanner made of them

| Parameter | |
| :--- | :--- |
| `d` | the document |
| `line` | the line |
| `classes` | a class for each byte of the line, changed where a run is named |
| `n` | how many bytes |

### state_at

```mach
pub fun state_at(d: *Doc, line: usize) mide.text.syntax.State
```

the state the scanner starts a line in

### free

```mach
pub fun free(d: *Doc)
```

release everything the document holds

### dirty

```mach
pub fun dirty(d: *Doc) bool
```

whether the text differs from what is on disk

### lo

```mach
pub fun lo(s: *Sel) Pos
```

the start of a selection

### hi

```mach
pub fun hi(s: *Sel) Pos
```

the end of a selection

### empty

```mach
pub fun empty(s: *Sel) bool
```

whether a selection covers no text

### primary

```mach
pub fun primary(d: *Doc) *Sel
```

the primary selection

### edit

```mach
pub fun edit(d: *Doc, from: Pos, to: Pos, text: *u8, n: usize) Pos
```

replace the text between two positions, the one way a document changes

| Parameter | |
| :--- | :--- |
| `d` | the document |
| `from` | where the range starts |
| `to` | where it ends, not before from |
| `text` | what goes in its place |
| `n` | its length in bytes |
| **returns** | the position after the text put in |

### group

```mach
pub fun group(d: *Doc, kind: Kind)
```

start a new undo group, unless this edit continues the last one

typing runs into one step and so does deleting, until the cursor moves or another kind of
edit comes between.

| Parameter | |
| :--- | :--- |
| `d` | the document |
| `kind` | what the group does, OTHER for one that never runs on |

### settle

```mach
pub fun settle(d: *Doc)
```

end the current group, as a cursor move does

### place

```mach
pub fun place(d: *Doc, p: Pos)
```

put one cursor at a position

### tidy

```mach
pub fun tidy(d: *Doc)
```

keep the selections in order with none overlapping, the primary followed through

### insert

```mach
pub fun insert(d: *Doc, text: *u8, n: usize)
```

replace every selection with some text, each cursor left after its own copy

| Parameter | |
| :--- | :--- |
| `d` | the document |
| `text` | the text |
| `n` | its length in bytes |

### undo

```mach
pub fun undo(d: *Doc) bool
```

take back the last group of edits

| Parameter | |
| :--- | :--- |
| `d` | the document |
| **returns** | whether there was one |

### redo

```mach
pub fun redo(d: *Doc) bool
```

put back the last group undo took

| Parameter | |
| :--- | :--- |
| `d` | the document |
| **returns** | whether there was one |

