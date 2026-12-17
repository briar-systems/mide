[mide](../README.md) / [text](README.md) / **edit**

# mide.text.edit

what a cursor can do: every motion and every edit a command names

each works on a document and all of its selections at once and draws nothing, so a key, a
palette entry and a test reach the same code. a motion is one row of an enum resolved by
target, and an edit is a loop of doc.edit over the selections.

Source: [`src/text/edit.mach`](../../../src/text/edit.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Opts`](#opts) | `rec` | how text is laid out and indented |
| [`Motion`](#motion) | `def` | where a cursor can go |

| Functions | |
| :--- | :--- |
| [`x_of`](#x_of) | the display column of a byte offset in a line, tabs expanded |
| [`col_at`](#col_at) | the byte offset of the character drawn at a display column, the line's end past its last |
| [`indent_of`](#indent_of) | the offset of the first character past a line's indent |
| [`move`](#move) | move every cursor, extending its selection or leaving it behind |
| [`collapse`](#collapse) | one cursor where the primary is, every selection dropped |
| [`select_all`](#select_all) | select the whole text |
| [`word_at`](#word_at) | the word around a position, empty where there is none |
| [`line_at`](#line_at) | the whole of a line and its newline |
| [`select_lines`](#select_lines) | grow every selection to whole lines |
| [`add_cursor`](#add_cursor) | add a cursor on the row above or below the last one in that direction |
| [`find`](#find) | find some text from a position, on one line at a time |
| [`matches`](#matches) | every place some text occurs, without overlap, in order |
| [`add_next`](#add_next) | select the word under a lone cursor, or add the next place the primary's text occurs |
| [`type`](#type) | type some text at every cursor |
| [`put`](#put) | put some text in at every cursor as one step, as a paste does |
| [`newline`](#newline) | break the line at every cursor, the new line indented as the one it left and one step deeper after an opening bracket |
| [`indent`](#indent) | indent the lines the selections touch, or at lone cursors step to the next indent stop |
| [`outdent`](#outdent) | take one step of indent off the lines the selections touch |
| [`delete`](#delete) | delete each selection, or from each lone cursor to where a motion takes it |
| [`delete_lines`](#delete_lines) | delete the lines the selections touch |
| [`duplicate`](#duplicate) | copy the lines the selections touch below themselves, the selections moving onto the copy |
| [`move_lines`](#move_lines) | move the lines the selections touch one line up or down |
| [`toggle_comment`](#toggle_comment) | comment the lines the selections touch, or uncomment them when every one is a comment |
| [`copy`](#copy) | append the text of the selections, one to a line, a lone cursor giving its whole line |
| [`cut`](#cut) | copy as copy does, then delete what was copied |
| [`paste`](#paste) | paste some text: one line to each cursor when there are as many lines as cursors, else all of it at every cursor |
| [`replace_all`](#replace_all) | replace every place some text occurs |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `LEFT` | `Motion` | `0` |  |
| `RIGHT` | `Motion` | `1` |  |
| `UP` | `Motion` | `2` |  |
| `DOWN` | `Motion` | `3` |  |
| `WORD_LEFT` | `Motion` | `4` |  |
| `WORD_RIGHT` | `Motion` | `5` |  |
| `HOME` | `Motion` | `6` | the first character past the indent, then the line's start |
| `END` | `Motion` | `7` |  |
| `PAGE_UP` | `Motion` | `8` |  |
| `PAGE_DOWN` | `Motion` | `9` |  |
| `TOP` | `Motion` | `10` |  |
| `BOTTOM` | `Motion` | `11` |  |

## Types

### Opts

```mach
pub rec Opts {
    tab:     i32;
    spaces:  bool;
    comment: str;
    page:    usize;
}
```

how text is laid out and indented

| Field | Type | |
| :--- | :--- | :--- |
| `tab` | `i32` | cells a tab advances to a multiple of, and the width of one indent |
| `spaces` | `bool` | indent with spaces rather than a tab |
| `comment` | `str` | what starts a line comment in this document's language, or nil |
| `page` | `usize` | lines a page motion moves by |

### Motion

```mach
pub def Motion: u8
```

where a cursor can go

## Functions

### x_of

```mach
pub fun x_of(ln: *Bytes, col: usize, tab: i32) i32
```

the display column of a byte offset in a line, tabs expanded

### col_at

```mach
pub fun col_at(ln: *Bytes, x: i32, tab: i32) usize
```

the byte offset of the character drawn at a display column, the line's end past its last

### indent_of

```mach
pub fun indent_of(ln: *Bytes) usize
```

the offset of the first character past a line's indent

### move

```mach
pub fun move(d: *Doc, o: *Opts, m: Motion, extend: bool)
```

move every cursor, extending its selection or leaving it behind

| Parameter | |
| :--- | :--- |
| `d` | the document |
| `o` | the layout |
| `m` | the motion |
| `extend` | keep each anchor, so the selection grows to the new place |

### collapse

```mach
pub fun collapse(d: *Doc)
```

one cursor where the primary is, every selection dropped

### select_all

```mach
pub fun select_all(d: *Doc)
```

select the whole text

### word_at

```mach
pub fun word_at(d: *Doc, p: Pos) Sel
```

the word around a position, empty where there is none

### line_at

```mach
pub fun line_at(d: *Doc, l: usize) Sel
```

the whole of a line and its newline

### select_lines

```mach
pub fun select_lines(d: *Doc)
```

grow every selection to whole lines

### add_cursor

```mach
pub fun add_cursor(d: *Doc, o: *Opts, down: bool)
```

add a cursor on the row above or below the last one in that direction

| Parameter | |
| :--- | :--- |
| `d` | the document |
| `o` | the layout |
| `down` | below rather than above |

### find

```mach
pub fun find(d: *Doc, needle: *u8, n: usize, from: Pos, back: bool, fold: bool, out: *Sel) bool
```

find some text from a position, on one line at a time

| Parameter | |
| :--- | :--- |
| `d` | the document |
| `needle` | the text, holding no newline |
| `n` | its length in bytes |
| `from` | where to start looking |
| `back` | look toward the start rather than the end |
| `fold` | ignore ascii case |
| `out` | receives the match |
| **returns** | whether there is one, the search wrapping round the text's ends |

### matches

```mach
pub fun matches(d: *Doc, needle: *u8, n: usize, fold: bool, out: *Vector[Pos])
```

every place some text occurs, without overlap, in order

| Parameter | |
| :--- | :--- |
| `d` | the document |
| `needle` | the text, holding no newline |
| `n` | its length in bytes |
| `fold` | ignore ascii case |
| `out` | receives where each match starts, after what it held |

### add_next

```mach
pub fun add_next(d: *Doc)
```

select the word under a lone cursor, or add the next place the primary's text occurs

### type

```mach
pub fun type(d: *Doc, text: *u8, n: usize)
```

type some text at every cursor

### put

```mach
pub fun put(d: *Doc, text: *u8, n: usize)
```

put some text in at every cursor as one step, as a paste does

### newline

```mach
pub fun newline(d: *Doc, o: *Opts)
```

break the line at every cursor, the new line indented as the one it left and one step
deeper after an opening bracket

### indent

```mach
pub fun indent(d: *Doc, o: *Opts)
```

indent the lines the selections touch, or at lone cursors step to the next indent stop

### outdent

```mach
pub fun outdent(d: *Doc, o: *Opts)
```

take one step of indent off the lines the selections touch

### delete

```mach
pub fun delete(d: *Doc, o: *Opts, m: Motion)
```

delete each selection, or from each lone cursor to where a motion takes it

| Parameter | |
| :--- | :--- |
| `d` | the document |
| `o` | the layout |
| `m` | the motion a lone cursor deletes through |

### delete_lines

```mach
pub fun delete_lines(d: *Doc)
```

delete the lines the selections touch

### duplicate

```mach
pub fun duplicate(d: *Doc)
```

copy the lines the selections touch below themselves, the selections moving onto the copy

### move_lines

```mach
pub fun move_lines(d: *Doc, down: bool)
```

move the lines the selections touch one line up or down

### toggle_comment

```mach
pub fun toggle_comment(d: *Doc, o: *Opts)
```

comment the lines the selections touch, or uncomment them when every one is a comment

### copy

```mach
pub fun copy(d: *Doc, out: *Bytes)
```

append the text of the selections, one to a line, a lone cursor giving its whole line

| Parameter | |
| :--- | :--- |
| `d` | the document |
| `out` | receives the text |

### cut

```mach
pub fun cut(d: *Doc, o: *Opts, out: *Bytes)
```

copy as copy does, then delete what was copied

### paste

```mach
pub fun paste(d: *Doc, text: *u8, n: usize)
```

paste some text: one line to each cursor when there are as many lines as cursors, else
all of it at every cursor

### replace_all

```mach
pub fun replace_all(d: *Doc, needle: *u8, n: usize, with: *u8, m: usize, fold: bool) usize
```

replace every place some text occurs

| Parameter | |
| :--- | :--- |
| `d` | the document |
| `needle` | the text to find |
| `n` | its length |
| `with` | what replaces it |
| `m` | its length |
| `fold` | ignore ascii case |
| **returns** | how many were replaced |

