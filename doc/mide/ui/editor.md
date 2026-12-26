[mide](../README.md) / [ui](README.md) / **editor**

# mide.ui.editor

the editor: one document drawn in a rect, typed into and pointed at

the view draws only the rows it shows: a gutter of marks and line numbers, then the
text with each byte in its syntax class's style, the selections behind it and the
diagnostics under it. a line is one row, or as many as it takes to fit the view where
the text is wrapped, and the view scrolls by rows either way. it takes the pointer: a press places the cursor, a double press
takes the word and a triple the line, alt adds a cursor, shift or a drag extends, and the
wheel scrolls. it takes no key: typing and everything else a key can do is a command,
run by the host in the order the keys came before the view is drawn.

a document with more rows than the view has a scroll bar in its last column, its thumb
the rows in view and its track marking the cursor's line, matches and problems.

Source: [`src/ui/editor.mach`](../../../src/ui/editor.mach)

Uses types from [`mide.text.doc`](../text/doc.md), [`mide.text.edit`](../text/edit.md).

| Type | | |
| :--- | :--- | :--- |
| [`Look`](#look) | `rec` | how the text is drawn |
| [`Mark`](#mark) | `rec` | a span the view underlines, as a diagnostic's |
| [`Marks`](#marks) | `rec` | what is shown beside and under the text |
| [`Out`](#out) | `rec` | what the view did this frame |

| Functions | |
| :--- | :--- |
| [`wide`](#wide) | the columns a document takes to show its longest line whole, its gutter with it |
| [`view`](#view) | draw a document in a rect and take the typing and the pointer meant for it |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `usize` | `0 - 1` | no line |
| `WHEEL` | `usize` | `3` | lines one step of the wheel scrolls |

## Types

### Look

```mach
pub rec Look {
    syntax:     *loom.core.cell.Style;
    selection:  loom.core.color.Color;
    other:      loom.core.color.Color;
    on_other:   loom.core.color.Color;
    other_sel:  loom.core.color.Color;
    gutter:     loom.core.cell.Style;
    gutter_now: loom.core.cell.Style;
    levels:     [4]loom.core.color.Color;
    numbers:    bool;
    wrap:       bool;
    named:      bool;
    margin:     usize;
    bar:        bool;
    track:      loom.core.cell.Style;
    thumb:      loom.core.cell.Style;
    found:      loom.core.color.Color;
    still:      bool;
}
```

how the text is drawn

| Field | Type | |
| :--- | :--- | :--- |
| `syntax` | `*loom.core.cell.Style` | the style of each syntax class |
| `selection` | `loom.core.color.Color` | behind selected text |
| `other` | `loom.core.color.Color` | the cursor of another at work in the document |
| `on_other` | `loom.core.color.Color` | what is under that cursor |
| `other_sel` | `loom.core.color.Color` | behind the text another has selected |
| `gutter` | `loom.core.cell.Style` | line numbers |
| `gutter_now` | `loom.core.cell.Style` | the cursor's line number |
| `levels` | `[4]loom.core.color.Color` | the color of a mark by its level: none, error, warning, note |
| `numbers` | `bool` | show line numbers |
| `wrap` | `bool` | cut a line too long for the view into rows |
| `named` | `bool` | color names by what a language server said they are |
| `margin` | `usize` | rows kept between the cursor and the view's edge |
| `bar` | `bool` | a scroll bar at the right edge of a document taller than the view |
| `track` | `loom.core.cell.Style` | the bar's track |
| `thumb` | `loom.core.cell.Style` | its thumb |
| `found` | `loom.core.color.Color` | the color of a search match marked in the track |
| `still` | `bool` | it is only looked at: it scrolls, and takes no press and no typing |

### Mark

```mach
pub rec Mark {
    from:  Pos;
    to:    Pos;
    level: u8;
}
```

a span the view underlines, as a diagnostic's

| Field | Type | |
| :--- | :--- | :--- |
| `from` | `Pos` | where it starts |
| `to` | `Pos` | where it ends |
| `level` | `u8` | 1 for an error, 2 for a warning, 3 for a note |

### Marks

```mach
pub rec Marks {
    marks:   *Mark;
    nmarks:  usize;
    breaks:  *usize;
    nbreaks: usize;
    stopped: usize;
    others:  *mide.text.doc.Sel;
    nothers: usize;
    found:   *Pos;
    nfound:  usize;
}
```

what is shown beside and under the text

| Field | Type | |
| :--- | :--- | :--- |
| `marks` | `*Mark` | spans to underline |
| `nmarks` | `usize` | how many |
| `breaks` | `*usize` | lines holding a breakpoint |
| `nbreaks` | `usize` | how many |
| `stopped` | `usize` | the line the debugger stopped on, NONE for none |
| `others` | `*mide.text.doc.Sel` | the selections of others at work in the document |
| `nothers` | `usize` | how many |
| `found` | `*Pos` | where each match of a search starts, marked in the scroll bar |
| `nfound` | `usize` | how many |

### Out

```mach
pub rec Out {
    rs:     loom.core.ui.Response;
    gutter: usize;
    menu:   bool;
    cx:     i32;
    cy:     i32;
    turned: bool;
}
```

what the view did this frame

| Field | Type | |
| :--- | :--- | :--- |
| `rs` | `loom.core.ui.Response` | its response |
| `gutter` | `usize` | the line whose gutter was pressed, NONE for none |
| `menu` | `bool` | the right button was pressed over it, the cursor put where it was unless that is inside a selection |
| `cx` | `i32` | the screen column of the primary cursor, -1 when it is out of view |
| `cy` | `i32` | its row |
| `turned` | `bool` | the user scrolled it |

## Functions

### wide

```mach
pub fun wide(d: *Doc, tab: i32, numbers: bool) i32
```

the columns a document takes to show its longest line whole, its gutter with it

| Parameter | |
| :--- | :--- |
| `d` | the document |
| `tab` | the columns of a tab |
| `numbers` | line numbers are shown |

### view

```mach
pub fun view(u: *loom.core.ui.Ui, id: u64, area: loom.core.geom.Rect, d: *Doc, o: *mide.text.edit.Opts, look: *Look, marks: *Marks) Out
```

draw a document in a rect and take the typing and the pointer meant for it

| Parameter | |
| :--- | :--- |
| `u` | the ui to draw into |
| `id` | the view's id |
| `area` | the rect it takes |
| `d` | the document |
| `o` | how its text is laid out |
| `look` | how it is drawn |
| `marks` | what is shown beside and under it, or nil |
| **returns** | what the view did |

