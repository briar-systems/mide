[mide](../README.md) / [ui](README.md) / **panes**

# mide.ui.panes

the panes: the screen cut into a tree of splits, each leaf a stack of tabs

a node is a leaf or a split of two nodes, side by side or stacked. a leaf holds tabs and
shows one, and what a tab shows is its kind and an item the kind owns: nothing here knows
what either means. a node keeps its index for as long as it lives, so a leaf is named by
one number wherever the tree is cut around it.

a folded leaf gives its room away and is left one cell thick, and a split whose leaves
are all folded is as thin as they are: a row of headers, or a column of strips.

Source: [`src/ui/panes.mach`](../../../src/ui/panes.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Axis`](#axis) | `def` |  |
| [`Side`](#side) | `def` |  |
| [`Keep`](#keep) | `def` | what a split's size measures |
| [`Tab`](#tab) | `rec` | one tab |
| [`Node`](#node) | `rec` | one node |
| [`Layout`](#layout) | `rec` | the tree |

| Functions | |
| :--- | :--- |
| [`init`](#init) | one empty leaf filling the screen |
| [`free`](#free) | release everything the tree holds |
| [`named`](#named) | the leaf with a name, or NONE when it is gone |
| [`at`](#at) | a node by its index, which is only good until the next split |
| [`leaf`](#leaf) | whether an index names a leaf that lives |
| [`preview`](#preview) | the tab of a leaf that is a preview, or NONE |
| [`shown`](#shown) | the tab a leaf shows, or nil for an empty one |
| [`reorder`](#reorder) | move a leaf's tab to a place among its tabs, and show it |
| [`step`](#step) | move a leaf's shown tab one place left or right among its tabs |
| [`slot`](#slot) | the place in a row of tabs that a column falls at: before a tab over its left half, after it over its right half, and past the last beyond every tab |
| [`slot_x`](#slot_x) | the column a place in a row of tabs starts at |
| [`split`](#split) | cut a node in two, a new empty leaf beside it |
| [`remove`](#remove) | take a leaf out of the tree, one pane beside it taking its room |
| [`under`](#under) | whether a leaf lies under a node, or is it |
| [`first`](#first) | the first leaf under a node that is not folded, or its first leaf when all are |
| [`leaves`](#leaves) | every leaf under a node, in the order they lie |
| [`find`](#find) | the leaf holding a tab, and which of its tabs it is |
| [`thin`](#thin) | whether every leaf under a node is folded |
| [`ruled`](#ruled) | whether a split draws a rule between its children: two side by side, neither folded away |
| [`place`](#place) | lay the tree out over a rect: every node in its room, or one leaf over all of it |
| [`fill`](#fill) | lay one leaf over the whole screen, or with NONE put every pane back in its room |
| [`hit`](#hit) | the leaf drawn over a cell, or NONE on a rule |
| [`beside`](#beside) | the leaf next to one on a side, as they were last laid out |
| [`edge`](#edge) | the split whose cut bounds a leaf on a side, or NONE at the screen's edge |
| [`along`](#along) | the leaves of a node that lie along one of its edges |
| [`nudge`](#nudge) | move a split's cut, right or down for a positive count |
| [`resize`](#resize) | move a cut of a leaf toward a side |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `usize` | `0 - 1` |  |
| `LEAF` | `Axis` | `0` |  |
| `ROW` | `Axis` | `1` | two side by side, a rule between them |
| `COL` | `Axis` | `2` | two stacked, the lower one's header between them |
| `LEFT` | `Side` | `0` |  |
| `RIGHT` | `Side` | `1` |  |
| `UP` | `Side` | `2` |  |
| `DOWN` | `Side` | `3` |  |
| `SHARE` | `Keep` | `0` | the first child's share, in thousandths |
| `FIRST` | `Keep` | `1` | the first child's cells, held as the screen changes |
| `SECOND` | `Keep` | `2` | the second child's cells |

## Types

### Axis

```mach
pub def Axis: u8
```

### Side

```mach
pub def Side: u8
```

### Keep

```mach
pub def Keep: u8
```

what a split's size measures

### Tab

```mach
pub rec Tab {
    kind:    u8;
    item:    ptr;
    preview: bool;
    lent:    bool;
}
```

one tab

| Field | Type | |
| :--- | :--- | :--- |
| `kind` | `u8` | what it shows |
| `item` | `ptr` | which one, for a kind with several, or nil |
| `preview` | `bool` | it shows a file that is only looked at, and the next one looked at takes its place. a pane has one such at most |
| `lent` | `bool` | it is there for as long as what an agent left in it is not saved, and is not the user's until they look at it |

### Node

```mach
pub rec Node {
    axis:   Axis;
    up:     usize;
    a:      usize;
    b:      usize;
    keep:   Keep;
    size:   i32;
    tabs:   Vector[Tab];
    tab:    usize;
    folded: bool;
    r:      loom.core.geom.Rect;
    used:   bool;
    id:     usize;
}
```

one node

| Field | Type | |
| :--- | :--- | :--- |
| `axis` | `Axis` | LEAF, or how a split's two children lie |
| `up` | `usize` | the split it is in, or NONE for the root |
| `a` | `usize` | a split's first child, left or upper |
| `b` | `usize` | its second |
| `keep` | `Keep` | what size measures |
| `size` | `i32` | where the split is cut |
| `tabs` | `Vector[Tab]` | a leaf's tabs |
| `tab` | `usize` | the one shown |
| `folded` | `bool` | a leaf that gave its room away |
| `r` | `loom.core.geom.Rect` | where it was last laid out |
| `used` | `bool` | the slot holds a node |
| `id` | `usize` | its name, which no node of the tree is given after it, as its index is |

### Layout

```mach
pub rec Layout {
    nodes: Vector[Node];
    root:  usize;
    focus: usize;
    zoom:  usize;
    area:  loom.core.geom.Rect;
    born:  usize;
}
```

the tree

| Field | Type | |
| :--- | :--- | :--- |
| `nodes` | `Vector[Node]` | every node, a freed slot reused |
| `root` | `usize` | the node that fills the screen |
| `focus` | `usize` | the leaf that holds the keyboard |
| `zoom` | `usize` | the leaf laid over the whole screen, the rest given no room, or NONE |
| `area` | `loom.core.geom.Rect` | where the tree was last laid out |
| `born` | `usize` | how many nodes were ever made, the last one's name |

## Functions

### init

```mach
pub fun init(l: *Layout)
```

one empty leaf filling the screen

### free

```mach
pub fun free(l: *Layout)
```

release everything the tree holds

### named

```mach
pub fun named(l: *Layout, id: usize) usize
```

the leaf with a name, or NONE when it is gone

### at

```mach
pub fun at(l: *Layout, n: usize) *Node
```

a node by its index, which is only good until the next split

### leaf

```mach
pub fun leaf(l: *Layout, n: usize) bool
```

whether an index names a leaf that lives

### preview

```mach
pub fun preview(l: *Layout, n: usize) usize
```

the tab of a leaf that is a preview, or NONE

### shown

```mach
pub fun shown(l: *Layout, n: usize) *Tab
```

the tab a leaf shows, or nil for an empty one

### reorder

```mach
pub fun reorder(l: *Layout, n: usize, from: usize, slot: usize) usize
```

move a leaf's tab to a place among its tabs, and show it

| Parameter | |
| :--- | :--- |
| `l` | the tree |
| `n` | the leaf |
| `from` | the tab's index |
| `slot` | the place, as the index of the tab it goes before as they are now, or past the last for the end |
| **returns** | the tab's index from here |

### step

```mach
pub fun step(l: *Layout, n: usize, by: i64) bool
```

move a leaf's shown tab one place left or right among its tabs

| Parameter | |
| :--- | :--- |
| `l` | the tree |
| `n` | the leaf |
| `by` | -1 for left, 1 for right |
| **returns** | whether it moved, which it does not past either end |

### slot

```mach
pub fun slot(widths: *Vector[i32], first: usize, x0: i32, x: i32) usize
```

the place in a row of tabs that a column falls at: before a tab over its left half, after it
over its right half, and past the last beyond every tab

| Parameter | |
| :--- | :--- |
| `widths` | every tab's width in cells |
| `first` | the first tab drawn, the ones before it scrolled out of the row |
| `x0` | the column the first drawn tab starts at |
| `x` | the column |
| **returns** | the place, as the index of the tab it is before, from first to the count |

### slot_x

```mach
pub fun slot_x(widths: *Vector[i32], first: usize, x0: i32, at: usize) i32
```

the column a place in a row of tabs starts at

| Parameter | |
| :--- | :--- |
| `widths` | every tab's width in cells |
| `first` | the first tab drawn |
| `x0` | the column the first drawn tab starts at |
| `at` | the place, from first to the count |
| **returns** | the column |

### split

```mach
pub fun split(l: *Layout, n: usize, axis: Axis, first: bool, keep: Keep, size: i32) usize
```

cut a node in two, a new empty leaf beside it

| Parameter | |
| :--- | :--- |
| `l` | the tree |
| `n` | the node, a leaf or a whole split |
| `axis` | how the two lie |
| `first` | the new leaf comes first, left or above |
| `keep` | what size measures |
| `size` | where the cut is |
| **returns** | the new leaf |

### remove

```mach
pub fun remove(l: *Layout, n: usize) bool
```

take a leaf out of the tree, one pane beside it taking its room

the room goes to the nearest pane of its row that is not held at a size, and every other
pane keeps the cells it had. of two as near, it goes to the side the leaf was cut from, so
that a pane split off and closed again leaves the row as it was. a pane held at a size stays
held whichever cut it ends up under.

| Parameter | |
| :--- | :--- |
| `l` | the tree |
| `n` | the leaf, whose tabs are dropped |
| **returns** | whether it went: the root stays |

### under

```mach
pub fun under(l: *Layout, n: usize, leaf: usize) bool
```

whether a leaf lies under a node, or is it

### first

```mach
pub fun first(l: *Layout, n: usize) usize
```

the first leaf under a node that is not folded, or its first leaf when all are

### leaves

```mach
pub fun leaves(l: *Layout, n: usize, out: *Vector[usize])
```

every leaf under a node, in the order they lie

### find

```mach
pub fun find(l: *Layout, kind: u8, item: ptr, tab: *usize) usize
```

the leaf holding a tab, and which of its tabs it is

| Parameter | |
| :--- | :--- |
| `l` | the tree |
| `kind` | the tab's kind |
| `item` | its item, or nil for any of the kind |
| `tab` | receives the tab's index |
| **returns** | the leaf, or NONE |

### thin

```mach
pub fun thin(l: *Layout, n: usize) bool
```

whether every leaf under a node is folded

### ruled

```mach
pub fun ruled(l: *Layout, n: usize) bool
```

whether a split draws a rule between its children: two side by side, neither folded away

### place

```mach
pub fun place(l: *Layout, r: loom.core.geom.Rect)
```

lay the tree out over a rect: every node in its room, or one leaf over all of it

| Parameter | |
| :--- | :--- |
| `l` | the tree |
| `r` | where it goes |

### fill

```mach
pub fun fill(l: *Layout, n: usize)
```

lay one leaf over the whole screen, or with NONE put every pane back in its room

### hit

```mach
pub fun hit(l: *Layout, x: i32, y: i32) usize
```

the leaf drawn over a cell, or NONE on a rule

### beside

```mach
pub fun beside(l: *Layout, n: usize, side: Side) usize
```

the leaf next to one on a side, as they were last laid out

| Parameter | |
| :--- | :--- |
| `l` | the tree |
| `n` | the leaf |
| `side` | which way to look |
| **returns** | the leaf there, the one nearest level with the middle of this one, or NONE at the screen's edge |

### edge

```mach
pub fun edge(l: *Layout, n: usize, side: Side) usize
```

the split whose cut bounds a leaf on a side, or NONE at the screen's edge

### along

```mach
pub fun along(l: *Layout, n: usize, axis: Axis, end: bool, out: *Vector[usize])
```

the leaves of a node that lie along one of its edges

| Parameter | |
| :--- | :--- |
| `l` | the tree |
| `n` | the node |
| `axis` | the axis the edge is an end of |
| `end` | the edge is the node's far one |
| `out` | receives the leaves |

### nudge

```mach
pub fun nudge(l: *Layout, s: usize, by: i32)
```

move a split's cut, right or down for a positive count

the panes along the cut take up the move, and every other one keeps its size.

| Parameter | |
| :--- | :--- |
| `l` | the tree, placed |
| `s` | the split |
| `by` | the cells to move it |

### resize

```mach
pub fun resize(l: *Layout, n: usize, side: Side, by: i32) bool
```

move a cut of a leaf toward a side

the cut is the one on the leaf's right or under it, whichever way it is moved, so one arrow
grows the pane and the other shrinks it. a leaf at the screen's edge has none there, and
moves its other one.

| Parameter | |
| :--- | :--- |
| `l` | the tree, placed |
| `n` | the leaf |
| `side` | which way |
| `by` | how many cells |
| **returns** | whether there was a cut to move |

