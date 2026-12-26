[mide](../README.md) / [core](README.md) / **panels**

# mide.core.panels

panels: the views extensions fill with rows

a panel is a list the editor draws and a program only describes. its rows, which of them
is picked and where it docks are kept here, so the editor shows and moves a panel like
any view without calling into a program, and a program that ends leaves its panel
standing empty for the one that takes its place.

a panel's rows are given as a list, or on demand: a count, and a source that fills the
rows on screen. then only a window of them is kept, and the cursor is kept by its index.

Source: [`src/core/panels.mach`](../../../src/core/panels.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Tone`](#tone) | `def` | how a row, a part or a mark is colored |
| [`Style`](#style) | `def` | how a part's text is set, bits that may be joined |
| [`Side`](#side) | `def` | where a panel opens |
| [`Part`](#part) | `rec` | a run of a row's text in one tone |
| [`Row`](#row) | `rec` | one row, its texts places in its sheet's store |
| [`Sheet`](#sheet) | `rec` | rows and the texts they say |
| [`Column`](#column) | `rec` | a column the editor lines rows up in |
| [`Button`](#button) | `rec` | a button of a panel's detail, its texts places in the detail's store |
| [`Source`](#source) | `def` | what a panel asks of the program that fills it on demand: the rows from an index, as many as a count |
| [`Panel`](#panel) | `rec` | a panel |

| Functions | |
| :--- | :--- |
| [`tone_of`](#tone_of) | the tone of a name, or TONES for a name that is none |
| [`badge`](#badge) | whether a tone is drawn as a filled label |
| [`pad`](#pad) | the cells a part of a tone is drawn with past its text: a badge has a blank either side |
| [`coded`](#coded) | whether a tone is a class of code |
| [`sheet`](#sheet-1) | an empty sheet |
| [`wipe`](#wipe) | empty a sheet, keeping its storage |
| [`keep_in`](#keep_in) | keep a text in a sheet's store |
| [`keep_n`](#keep_n) | keep bytes of a text in a sheet's store |
| [`said`](#said) | a text of a sheet |
| [`parts`](#parts) | the parts of a row, as many as it has |
| [`find`](#find) | the panel of a name, or nil |
| [`by_serial`](#by_serial) | the panel of a serial, or nil when it is gone |
| [`named`](#named) | the panel of a name, made empty and no one's when there is none: one a saved arrangement names before its extension is there waits for it so |
| [`remove`](#remove) | take a panel away and let go of it: one an opener made, whose tab closed |
| [`live`](#live) | whether something fills a panel now: an extension that is running, or the editor |
| [`index`](#index) | the place of a panel among them all |
| [`offered`](#offered) | whether a person picks a panel by name, in the list of views: an opener's views are a file's and open with it |
| [`of_file`](#of_file) | whether a panel is a view of a file an opener made |
| [`filled`](#filled) | how many panels are offered now |
| [`nth`](#nth) | the nth of the panels that are offered, from 0, or nil |
| [`retitle`](#retitle) | set what a panel's tab says |
| [`hint`](#hint) | set what a panel says with no rows |
| [`set_columns`](#set_columns) | set the columns a panel's rows of cells are set in, or its detail's |
| [`text`](#text) | a text of a row of the rows |
| [`on_demand`](#on_demand) | whether a panel's rows are filled on demand |
| [`total`](#total) | how many rows a panel has in all, shown or not |
| [`row`](#row-1) | the row of an index among all the rows, or nil while it is not filled |
| [`shown`](#shown) | how many rows are shown: all of them, but for those under a folded heading |
| [`nth_shown`](#nth_shown) | the index among all the rows of the nth row shown |
| [`place`](#place) | where among the rows shown a row is, or the nearest shown before it |
| [`picked`](#picked) | the id of the row the cursor is on, "" when it is on none |
| [`foldable`](#foldable) | whether a row can be folded: a heading with an id, of a panel given its rows as a list |
| [`fold`](#fold) | fold a heading that is open, and open one that is folded |
| [`select`](#select) | put the cursor on the row of an id, when there is one |
| [`select_at`](#select_at) | put the cursor on the row of an index, which is unfolded into view |
| [`clear`](#clear) | begin giving a panel new rows, the id of the picked one kept to find it again |
| [`keep`](#keep) | keep a text in a panel's store |
| [`settle`](#settle) | once the new rows are in, fold the headings that are folded and put the cursor back on the row it was on, or the nearest there is that can be picked |
| [`starts_folded`](#starts_folded) | a heading being folded starts folded the first time it is seen, when it says so |
| [`nudge`](#nudge) | move the cursor off a row it cannot rest on, the way it was going |
| [`choose`](#choose) | a row is chosen: a heading that folds is folded or opened, and any other row's id goes to the program that fills the panel |
| [`stops`](#stops) | how many stops a row has |
| [`stop_part`](#stop_part) | the part of a row the cursor's stop is on, or NONE |
| [`step`](#step) | move the cursor among the stops of the rows, a step one way or to an end of its row |
| [`hold_stop`](#hold_stop) | the cursor is kept on a stop of its row |
| [`tell`](#tell) | tell the program where the cursor moved, once for each place it comes to rest on, from a panel with the keyboard |
| [`resize`](#resize) | a panel is drawn at a width, and its program is told when that is not the width it was |
| [`resized`](#resized) | tell a panel's program the width it has, when it has one and the program asked to be told |
| [`detail_resize`](#detail_resize) | a panel's detail is drawn, or would be, with rows so many cells wide, which its program is told when it changed |
| [`detail_resized`](#detail_resized) | tell a panel's program the width its detail is drawn at, once it has been drawn |
| [`look`](#look) | a panel is drawn with these rows on screen, which its program is told when they are not the ones it was told of |
| [`scrolled`](#scrolled) | tell a panel's program which rows are on screen, once it has been drawn with any |
| [`near`](#near) | ask for the rows on screen and a page either side of them, those that are not filled |
| [`again`](#again) | ask at once for the rows of each panel on screen whose program let go of them, so they are filled before the panel is drawn again and it does not blink |
| [`undraw`](#undraw) | a frame begins, and no panel is on screen until it is drawn in it |
| [`owes`](#owes) | whether a panel owes its program where the cursor went: it moved to a row not filled yet, and is told once the fill brings it in |
| [`choose_detail`](#choose_detail) | the detail's row the cursor is on, a chosen one's id going to the program |
| [`header_at`](#header_at) | where the header of a sheet's columns goes: before its first row set in them, or NONE when it has none or no columns |
| [`unhand`](#unhand) | the project's state is read again, so each view is handed what it kept once more |
| [`restored`](#restored) | hand a view what it kept, when its program asked to be handed it, once for each time the project's state is read, however often the view is added again |
| [`tell_detail`](#tell_detail) | tell the program where the detail's cursor moved |
| [`detail_settle`](#detail_settle) | give a panel's detail new rows and buttons, the detail's cursor kept on the row of the id it was on |
| [`demand`](#demand) | fill a panel on demand from here on, with a count of rows, what is filled let go |
| [`recount`](#recount) | a panel filled on demand has a count of rows now, and none filled |
| [`sight`](#sight) | the first of the rows on screen, which start at first and are n, moved the least that brings the cursor's row into sight when the cursor was put where it is to be seen |
| [`refill`](#refill) | the rows filled are let go, to be filled again as they are shown |
| [`want`](#want) | ask for the rows of a range that are not filled, when none are being asked for |
| [`filled_in`](#filled_in) | take in rows filled on demand |
| [`unfilled`](#unfilled) | the fill asked for at a gen failed, so it is not asked again until the rows are said to have changed |
| [`copy_row`](#copy_row) | copy a row and its texts from one sheet to the end of another |
| [`line`](#line) | a row as it reads: set in by its depth, its mark, its parts or its text, and its detail, cells parted by two blanks |
| [`orphan`](#orphan) | every panel of an extension is left no one's and empty, as the extension ends |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `PLAIN` | `Tone` | `0` |  |
| `MUTED` | `Tone` | `1` |  |
| `ADDED` | `Tone` | `2` |  |
| `CHANGED` | `Tone` | `3` |  |
| `REMOVED` | `Tone` | `4` |  |
| `ERROR` | `Tone` | `5` |  |
| `WARNING` | `Tone` | `6` |  |
| `NOTE` | `Tone` | `7` |  |
| `LANE` | `Tone` | `8` | the first of the eight lanes of a graph, lane1 |
| `LANES` | `usize` | `8` |  |
| `REF` | `Tone` | `16` | the first badge: a filled label |
| `HEAD` | `Tone` | `17` |  |
| `TAG` | `Tone` | `18` |  |
| `REMOTE` | `Tone` | `19` |  |
| `CODE` | `Tone` | `20` | the first class of code, keyword, colored as the theme colors code |
| `CODES` | `usize` | `10` |  |
| `TONES` | `usize` | `30` |  |
| `FIRST` | `usize` | `8` | the tones before this are api 1.0's |
| `LATER` | `usize` | `20` | the tones from this on are api 1.2's |
| `TONE_NAMES` | `[TONES]str` | `[TONES]str{...}` | the names of the tones |
| `BOLD` | `Style` | `1` |  |
| `ITALIC` | `Style` | `2` |  |
| `UNDERLINE` | `Style` | `4` |  |
| `STRIKE` | `Style` | `8` |  |
| `DIM` | `Style` | `16` |  |
| `STYLES` | `usize` | `5` |  |
| `STYLE_NAMES` | `[STYLES]str` | `[STYLES]str{...}` | the names of the styles, a bit's after the bit before it |
| `LEFT` | `Side` | `0` |  |
| `BOTTOM` | `Side` | `1` |  |
| `MAIN` | `Side` | `2` | where documents open, as a tab among them |
| `BESIDE` | `Side` | `3` | in a pane beside the document being worked on |
| `WINDOW` | `usize` | `1024` | the most rows a panel filled on demand keeps filled |
| `NONE` | `usize` | `0 - 1` | no row |

## Variables

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `all` | `Vector[*Panel]` |  | every panel there is, each at an address it keeps until it is removed |

## Types

### Tone

```mach
pub def Tone: u8
```

how a row, a part or a mark is colored

### Style

```mach
pub def Style: u8
```

how a part's text is set, bits that may be joined

### Side

```mach
pub def Side: u8
```

where a panel opens

### Part

```mach
pub rec Part {
    text:  u32;
    tone:  Tone;
    stop:  bool;
    cell:  u8;
    style: Style;
}
```

a run of a row's text in one tone

| Field | Type | |
| :--- | :--- | :--- |
| `text` | `u32` | its text, a place in its sheet's store |
| `tone` | `Tone` | how it is colored |
| `stop` | `bool` | the cursor can rest on it, in a panel whose cursor moves by parts |
| `cell` | `u8` | the column it is in, for a row of cells |
| `style` | `Style` | how its text is set |

### Row

```mach
pub rec Row {
    id:     u32;
    text:   u32;
    detail: u32;
    mark:   u32;
    tone:   Tone;
    head:   bool;
    depth:  u8;
    folded: bool;
    menu:   bool;
    parts:  u32;
    n:      u32;
    cells:  bool;
}
```

one row, its texts places in its sheet's store

| Field | Type | |
| :--- | :--- | :--- |
| `id` | `u32` | what it is to the program, told when it is picked. a row with none cannot be |
| `text` | `u32` | what it says, for a row with no parts |
| `detail` | `u32` | said after it, dimmer |
| `mark` | `u32` | a letter or two before it |
| `tone` | `Tone` | how the mark is colored, or the text of a row with no mark |
| `head` | `bool` | it is a heading over the rows after it |
| `depth` | `u8` | how far in it is set |
| `folded` | `bool` | a heading whose rows are hidden |
| `menu` | `bool` | choosing it opens a list to pick from, which one press does |
| `parts` | `u32` | its first part in its sheet |
| `n` | `u32` | how many parts it has, 0 for a row of text |
| `cells` | `bool` | its parts are set in the panel's columns, each by its cell |

### Sheet

```mach
pub rec Sheet {
    rows:  Vector[Row];
    parts: Vector[Part];
    store: Bytes;
}
```

rows and the texts they say

| Field | Type | |
| :--- | :--- | :--- |
| `rows` | `Vector[Row]` | the rows |
| `parts` | `Vector[Part]` | their parts |
| `store` | `Bytes` | their texts, each ended by a 0, place 0 the empty one |

### Column

```mach
pub rec Column {
    name:  str;
    width: i32;
    right: bool;
}
```

a column the editor lines rows up in

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | what its header says, owned |
| `width` | `i32` | its cells, or 0 to fill what the others leave |
| `right` | `bool` | its text is set against its right edge |

### Button

```mach
pub rec Button {
    label:   u32;
    command: u32;
    key:     u32;
    off:     u32;
}
```

a button of a panel's detail, its texts places in the detail's store

| Field | Type | |
| :--- | :--- | :--- |
| `label` | `u32` | what it says |
| `command` | `u32` | the command it runs, or 0 |
| `key` | `u32` | the key it presses in the panel, for one that runs no command, or 0 |
| `off` | `u32` | why it is greyed, or 0 for one that can be pressed |

### Source

```mach
pub def Source: fun(*Panel, usize, usize)
```

what a panel asks of the program that fills it on demand: the rows from an index, as many
as a count. the rows come back to fill

### Panel

```mach
pub rec Panel {
    name:     str;
    title:    str;
    empty:    str;
    owner:    u16;
    side:     Side;
    family:   str;
    serial:   u64;
    path:     str;
    made:     bool;
    list:     Sheet;
    at:       usize;
    stops:    bool;
    stop:     usize;
    columns:  Vector[Column];
    folds:    Vector[str];
    seen:     Vector[usize];
    source:   Source;
    count:    usize;
    first:    usize;
    gen:      u64;
    asking:   bool;
    failed:   bool;
    fill:     u32;
    moved:    u32;
    told:     [2]usize;
    retell:   bool;
    detail:   Sheet;
    brief:    Row;
    dcolumns: Vector[Column];
    buttons:  Vector[Button];
    inside:   bool;
    dat:      usize;
    dof:      str;
    dtop:     bool;
    seen_dat: bool;
    dpick:    u32;
    dmoved:   u32;
    restore:  u32;
    handed:   bool;
    dtold:    usize;
    pick:     u32;
    run:      str;
    rev:      u64;
    reveal:   bool;
    width:    usize;
    resized:  u32;
    top:      usize;
    tall:     usize;
    drawn:    bool;
    scrolled: u32;
    seen_at:  [2]usize;
    dwidth:   usize;
    dresized: u32;
}
```

a panel

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | what settings and programs call it, which begins with its extension's id |
| `title` | `str` | what its tab says |
| `empty` | `str` | what it says with no rows |
| `owner` | `u16` | the extension that fills it, or 0 while none does |
| `side` | `Side` | where it opens |
| `family` | `str` | the name commands for it are at: its own, or the opener's that made it, owned |
| `serial` | `u64` | a number no other panel is given, by which what comes back late finds it |
| `path` | `str` | the file an opener opened in it, owned, or nil |
| `made` | `bool` | an opener's program set it up, as its open function must |
| `list` | `Sheet` | its rows: all of them, or the window filled of a panel filled on demand |
| `at` | `usize` | the row the cursor is on, by its index among all the rows |
| `stops` | `bool` | the cursor moves by the parts that are stops, not by rows alone |
| `stop` | `usize` | the stop of its row the cursor is on, counted from 0 |
| `columns` | `Vector[Column]` | the columns its rows of cells are set in |
| `folds` | `Vector[str]` | the ids of the headings folded, owned |
| `seen` | `Vector[usize]` | the rows shown, folded ones left out, by their index |
| `source` | `Source` | what fills rows on demand, or nil for a panel given them as a list |
| `count` | `usize` | how many rows a panel filled on demand has |
| `first` | `usize` | the index of the first row of the window filled |
| `gen` | `u64` | counts the times the filled rows were let go, so rows filled before are not taken |
| `asking` | `bool` | rows are being filled, and none more are asked for until they come |
| `failed` | `bool` | the fill failed, and is not asked again until the rows are said to have changed |
| `fill` | `u32` | the function that fills rows on demand |
| `moved` | `u32` | the function called as the cursor moves |
| `told` | `[2]usize` | where the cursor was when moved was last called, its row and its stop |
| `retell` | `bool` | moved is called again where the cursor is, as rows filled anew come in |
| `detail` | `Sheet` | the rows of the area beside the rows |
| `brief` | `Row` | what is said of the picked row where there is no room for its detail, a row of parts in the detail's sheet that is none of its rows |
| `dcolumns` | `Vector[Column]` | the columns the detail's rows of cells are set in |
| `buttons` | `Vector[Button]` | the detail's buttons |
| `inside` | `bool` | the keyboard is in the detail, not the rows |
| `dat` | `usize` | the detail's row the cursor is on |
| `dof` | `str` | the id of the row its detail was last given for, owned |
| `dtop` | `bool` | the detail is of another row than before, and is to be shown from its top |
| `seen_dat` | `bool` | that row was in view when the detail was last drawn, and can be chosen |
| `dpick` | `u32` | the function called with a detail row's id when it is chosen |
| `dmoved` | `u32` | the function called as the detail's cursor moves |
| `restore` | `u32` | the function handed what the view kept, as a project opens where it was left off |
| `handed` | `bool` | whether it was handed that since the project's state was last read |
| `dtold` | `usize` | where the detail's cursor was when dmoved was last called |
| `pick` | `u32` | the function called with a row's id when it is chosen |
| `run` | `str` | for a panel the editor fills itself, the command a chosen row runs. nil for an extension's |
| `rev` | `u64` | counts every change to what it shows |
| `reveal` | `bool` | the cursor's row is to be scrolled into view |
| `width` | `usize` | the cells a row set in no further has, as it was last drawn, 0 until it is |
| `resized` | `u32` | the function called with the width as it changes |
| `top` | `usize` | the first of the rows on screen, among those shown, as it was last drawn |
| `tall` | `usize` | how many rows the screen has room for, 0 until it is drawn |
| `drawn` | `bool` | it was drawn in the last frame, so it is on screen now |
| `scrolled` | `u32` | the function called with the first and last row on screen as they change |
| `seen_at` | `[2]usize` | the rows scrolled was last called with, or would have been |
| `dwidth` | `usize` | the cells a row of its detail has, beside the rows or in a box, 0 until it is drawn |
| `dresized` | `u32` | the function called with that as it changes |

## Functions

### tone_of

```mach
pub fun tone_of(name: str) usize
```

the tone of a name, or TONES for a name that is none

### badge

```mach
pub fun badge(t: Tone) bool
```

whether a tone is drawn as a filled label

### pad

```mach
pub fun pad(t: Tone) i32
```

the cells a part of a tone is drawn with past its text: a badge has a blank either side

### coded

```mach
pub fun coded(t: Tone) bool
```

whether a tone is a class of code

### sheet

```mach
pub fun sheet() Sheet
```

an empty sheet

### wipe

```mach
pub fun wipe(s: *Sheet)
```

empty a sheet, keeping its storage

### keep_in

```mach
pub fun keep_in(s: *Sheet, text: str) u32
```

keep a text in a sheet's store

### keep_n

```mach
pub fun keep_n(s: *Sheet, text: *u8, n: usize) u32
```

keep bytes of a text in a sheet's store

### said

```mach
pub fun said(s: *Sheet, at: u32) str
```

a text of a sheet

### parts

```mach
pub fun parts(s: *Sheet, r: *Row) *Part
```

the parts of a row, as many as it has

### find

```mach
pub fun find(name: str) *Panel
```

the panel of a name, or nil

### by_serial

```mach
pub fun by_serial(serial: u64) *Panel
```

the panel of a serial, or nil when it is gone

### named

```mach
pub fun named(name: str) *Panel
```

the panel of a name, made empty and no one's when there is none: one a saved
arrangement names before its extension is there waits for it so

### remove

```mach
pub fun remove(p: *Panel)
```

take a panel away and let go of it: one an opener made, whose tab closed

### live

```mach
pub fun live(p: *Panel) bool
```

whether something fills a panel now: an extension that is running, or the editor

### index

```mach
pub fun index(p: *Panel) usize
```

the place of a panel among them all

### offered

```mach
pub fun offered(p: *Panel) bool
```

whether a person picks a panel by name, in the list of views: an opener's views are a
file's and open with it

### of_file

```mach
pub fun of_file(p: *Panel) bool
```

whether a panel is a view of a file an opener made

### filled

```mach
pub fun filled() usize
```

how many panels are offered now

### nth

```mach
pub fun nth(n: usize) *Panel
```

the nth of the panels that are offered, from 0, or nil

### retitle

```mach
pub fun retitle(p: *Panel, title: str)
```

set what a panel's tab says

### hint

```mach
pub fun hint(p: *Panel, empty: str)
```

set what a panel says with no rows

### set_columns

```mach
pub fun set_columns(p: *Panel, to: *Vector[Column], names: *str, widths: *i32, right: *bool, n: usize)
```

set the columns a panel's rows of cells are set in, or its detail's

| Parameter | |
| :--- | :--- |
| `p` | the panel |
| `to` | its columns or its detail's |
| `names` | what each column's header says |
| `widths` | each one's cells, 0 to fill |
| `right` | each one set against its right edge |
| `n` | how many there are |

### text

```mach
pub fun text(p: *Panel, at: u32) str
```

a text of a row of the rows

### on_demand

```mach
pub fun on_demand(p: *Panel) bool
```

whether a panel's rows are filled on demand

### total

```mach
pub fun total(p: *Panel) usize
```

how many rows a panel has in all, shown or not

### row

```mach
pub fun row(p: *Panel, i: usize) *Row
```

the row of an index among all the rows, or nil while it is not filled

### shown

```mach
pub fun shown(p: *Panel) usize
```

how many rows are shown: all of them, but for those under a folded heading

### nth_shown

```mach
pub fun nth_shown(p: *Panel, n: usize) usize
```

the index among all the rows of the nth row shown

### place

```mach
pub fun place(p: *Panel, i: usize) usize
```

where among the rows shown a row is, or the nearest shown before it

### picked

```mach
pub fun picked(p: *Panel) str
```

the id of the row the cursor is on, "" when it is on none

### foldable

```mach
pub fun foldable(p: *Panel, r: *Row) bool
```

whether a row can be folded: a heading with an id, of a panel given its rows as a list

### fold

```mach
pub fun fold(p: *Panel, at: usize)
```

fold a heading that is open, and open one that is folded

### select

```mach
pub fun select(p: *Panel, id: str) bool
```

put the cursor on the row of an id, when there is one

### select_at

```mach
pub fun select_at(p: *Panel, at: usize)
```

put the cursor on the row of an index, which is unfolded into view

### clear

```mach
pub fun clear(p: *Panel, kept: *Bytes)
```

begin giving a panel new rows, the id of the picked one kept to find it again

| Parameter | |
| :--- | :--- |
| `p` | the panel |
| `kept` | receives that id, to hand to settle |

### keep

```mach
pub fun keep(p: *Panel, s: str) u32
```

keep a text in a panel's store

### settle

```mach
pub fun settle(p: *Panel, kept: *Bytes)
```

once the new rows are in, fold the headings that are folded and put the cursor back on
the row it was on, or the nearest there is that can be picked

### starts_folded

```mach
pub fun starts_folded(p: *Panel, id: str)
```

a heading being folded starts folded the first time it is seen, when it says so

| Parameter | |
| :--- | :--- |
| `p` | the panel |
| `id` | the heading's id |

### nudge

```mach
pub fun nudge(p: *Panel, up: bool)
```

move the cursor off a row it cannot rest on, the way it was going

| Parameter | |
| :--- | :--- |
| `p` | the panel |
| `up` | it was moving up |

### choose

```mach
pub fun choose(p: *Panel, at: usize)
```

a row is chosen: a heading that folds is folded or opened, and any other row's id goes to
the program that fills the panel

### stops

```mach
pub fun stops(p: *Panel, r: *Row) usize
```

how many stops a row has

### stop_part

```mach
pub fun stop_part(p: *Panel, r: *Row) usize
```

the part of a row the cursor's stop is on, or NONE

### step

```mach
pub fun step(p: *Panel, step: i64)
```

move the cursor among the stops of the rows, a step one way or to an end of its row

| Parameter | |
| :--- | :--- |
| `p` | the panel |
| `step` | -1 or 1 for a stop, wrapping to the last or the first of the row before or after, -2 or 2 for the first or the last of its row |

### hold_stop

```mach
pub fun hold_stop(p: *Panel)
```

the cursor is kept on a stop of its row

### tell

```mach
pub fun tell(p: *Panel)
```

tell the program where the cursor moved, once for each place it comes to rest on, from a
panel with the keyboard. what a person did while it was owed goes to the program after it

### resize

```mach
pub fun resize(p: *Panel, width: usize)
```

a panel is drawn at a width, and its program is told when that is not the width it was

| Parameter | |
| :--- | :--- |
| `p` | the panel |
| `width` | the cells a row set in no further has |

### resized

```mach
pub fun resized(p: *Panel)
```

tell a panel's program the width it has, when it has one and the program asked to be told

### detail_resize

```mach
pub fun detail_resize(p: *Panel, width: usize)
```

a panel's detail is drawn, or would be, with rows so many cells wide, which its program is
told when it changed

### detail_resized

```mach
pub fun detail_resized(p: *Panel)
```

tell a panel's program the width its detail is drawn at, once it has been drawn

### look

```mach
pub fun look(p: *Panel, first: usize, n: usize) bool
```

a panel is drawn with these rows on screen, which its program is told when they are not the
ones it was told of

| Parameter | |
| :--- | :--- |
| `p` | the panel |
| `first` | the first of them, among the rows shown |
| `n` | how many the screen has room for |
| **returns** | whether its program is told, which may lay the rows out anew |

### scrolled

```mach
pub fun scrolled(p: *Panel)
```

tell a panel's program which rows are on screen, once it has been drawn with any

### near

```mach
pub fun near(p: *Panel)
```

ask for the rows on screen and a page either side of them, those that are not filled

### again

```mach
pub fun again() bool
```

ask at once for the rows of each panel on screen whose program let go of them, so they are
filled before the panel is drawn again and it does not blink

| Parameter | |
| :--- | :--- |
| **returns** | whether one of them has none of its rows until those asked for come in |

### undraw

```mach
pub fun undraw()
```

a frame begins, and no panel is on screen until it is drawn in it

### owes

```mach
pub fun owes(p: *Panel) bool
```

whether a panel owes its program where the cursor went: it moved to a row not filled yet,
and is told once the fill brings it in. a person's calls to the program wait on it while
the panel has the keyboard

### choose_detail

```mach
pub fun choose_detail(p: *Panel, at: usize)
```

the detail's row the cursor is on, a chosen one's id going to the program

### header_at

```mach
pub fun header_at(s: *Sheet, cols: usize) usize
```

where the header of a sheet's columns goes: before its first row set in them, or NONE
when it has none or no columns

| Parameter | |
| :--- | :--- |
| `s` | the sheet |
| `cols` | how many columns it is set in |

### unhand

```mach
pub fun unhand()
```

the project's state is read again, so each view is handed what it kept once more

### restored

```mach
pub fun restored(p: *Panel, state: str)
```

hand a view what it kept, when its program asked to be handed it, once for each time the
project's state is read, however often the view is added again

### tell_detail

```mach
pub fun tell_detail(p: *Panel)
```

tell the program where the detail's cursor moved

### detail_settle

```mach
pub fun detail_settle(p: *Panel, kept: str)
```

give a panel's detail new rows and buttons, the detail's cursor kept on the row of the
id it was on

### demand

```mach
pub fun demand(p: *Panel, source: Source, count: usize)
```

fill a panel on demand from here on, with a count of rows, what is filled let go

### recount

```mach
pub fun recount(p: *Panel, count: usize)
```

a panel filled on demand has a count of rows now, and none filled. the cursor stays
where it was, within the count

### sight

```mach
pub fun sight(p: *Panel, first: usize, n: usize) usize
```

the first of the rows on screen, which start at first and are n, moved the least that
brings the cursor's row into sight when the cursor was put where it is to be seen. the
editor and mide ext test both scroll by it, so a cursor the editor moves is always on
screen and its row filled

### refill

```mach
pub fun refill(p: *Panel)
```

the rows filled are let go, to be filled again as they are shown

### want

```mach
pub fun want(p: *Panel, from: usize, n: usize)
```

ask for the rows of a range that are not filled, when none are being asked for

| Parameter | |
| :--- | :--- |
| `p` | the panel |
| `from` | the first row wanted |
| `n` | how many |

### filled_in

```mach
pub fun filled_in(p: *Panel, gen: u64, from: usize, got: *Sheet) bool
```

take in rows filled on demand

they join the window when they touch it and it stays within WINDOW rows, and take its
place when not. rows asked for before the filled ones were let go are not taken.

| Parameter | |
| :--- | :--- |
| `p` | the panel |
| `gen` | the gen the rows were asked for at |
| `from` | the index of the first |
| `got` | the rows, in a sheet of their own |
| **returns** | whether they were taken |

### unfilled

```mach
pub fun unfilled(p: *Panel, gen: u64)
```

the fill asked for at a gen failed, so it is not asked again until the rows are said to
have changed

### copy_row

```mach
pub fun copy_row(from: *Sheet, r: *Row, to: *Sheet)
```

copy a row and its texts from one sheet to the end of another

### line

```mach
pub fun line(s: *Sheet, r: *Row, out: *Bytes)
```

a row as it reads: set in by its depth, its mark, its parts or its text, and its detail,
cells parted by two blanks

### orphan

```mach
pub fun orphan(owner: u16)
```

every panel of an extension is left no one's and empty, as the extension ends

