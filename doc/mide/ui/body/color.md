[mide](../../README.md) / [ui](../README.md) / [body](README.md) / **color**

# mide.ui.body.color

a popup's body that picks a color or a style: the theme's colors, the terminal's own color
and its 16 named ones, the 256 palette, and a color typed in hex

the swatches are a grid the arrows and the pointer move over: the theme's colors, the
named colors, the six planes of the palette's cube, and its ramp of grays. # begins a
color typed as rrggbb or rgb, its swatch shown as it is typed. a style is two colors and
attributes, so picking one has tab to change which color is being chosen and a letter or
a press for each attribute, over a line of text drawn in the style.

Source: [`src/ui/body/color.mach`](../../../../src/ui/body/color.mach)

Uses types from [`mide.ui.popup`](../popup.md).

| Type | | |
| :--- | :--- | :--- |
| [`Pick`](#pick) | `rec` | a pick under way |
| [`Palette`](#palette) | `rec` | the colors of the theme, offered as swatches over the grid |

| Functions | |
| :--- | :--- |
| [`begin`](#begin) | start a pick at a color |
| [`backed`](#backed) | a style on a background of its own, or on one given when it has none |
| [`hex_of`](#hex_of) | read a color from hex digits, six as rrggbb or three as rgb |
| [`width`](#width) | the columns the body takes on a screen of a width |
| [`keys`](#keys) | name the keys the body takes |
| [`body`](#body) | draw the picker and take its keys and presses |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `COLOR_HEIGHT` | `i32` | `13` | the rows the body takes for a color, and for a style |
| `STYLE_HEIGHT` | `i32` | `16` |  |

## Types

### Pick

```mach
pub rec Pick {
    ground: bool;
    gx:     i32;
    gy:     i32;
    off:    bool;
    hex:    [6]u8;
    nhex:   usize;
    typing: bool;
}
```

a pick under way

| Field | Type | |
| :--- | :--- | :--- |
| `ground` | `bool` | a style's background is being chosen, not its text color |
| `gx` | `i32` | the swatch chosen, along its row |
| `gy` | `i32` | its row, THEME for the theme's |
| `off` | `bool` | no swatch is the color, as one typed in hex |
| `hex` | `[6]u8` | the digits typed after a # |
| `nhex` | `usize` | how many |
| `typing` | `bool` | digits are being typed |

### Palette

```mach
pub rec Palette {
    at: *loom.core.color.Color;
    n:  usize;
}
```

the colors of the theme, offered as swatches over the grid

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `*loom.core.color.Color` | the colors |
| `n` | `usize` | how many |

## Functions

### begin

```mach
pub fun begin(p: *Pick, c: loom.core.color.Color)
```

start a pick at a color

| Parameter | |
| :--- | :--- |
| `p` | the pick |
| `c` | the color it starts on, a style's text color |

### backed

```mach
pub fun backed(st: loom.core.cell.Style, bg: loom.core.color.Color) loom.core.cell.Style
```

a style on a background of its own, or on one given when it has none

### hex_of

```mach
pub fun hex_of(s: *u8, n: usize, out: *loom.core.color.Color) bool
```

read a color from hex digits, six as rrggbb or three as rgb

| Parameter | |
| :--- | :--- |
| `s` | the digits |
| `n` | how many |
| `out` | receives the color |
| **returns** | whether they are one |

### width

```mach
pub fun width(screen: i32) i32
```

the columns the body takes on a screen of a width

### keys

```mach
pub fun keys(whole: bool, out: *mide.ui.popup.Keys)
```

name the keys the body takes

### body

```mach
pub fun body(u: *loom.core.ui.Ui, pop: *mide.ui.popup.Popup, s: *Pick, st: *loom.core.cell.Style, whole: bool, pal: *Palette, was: loom.core.cell.Style, first: loom.core.cell.Style)
```

draw the picker and take its keys and presses

the style is changed as a color is tried, so whatever else is drawn in it shows the
choice at once. the caller keeps what it was, to put back when the choice is given up.

| Parameter | |
| :--- | :--- |
| `u` | the ui to draw into |
| `pop` | the popup it is the body of |
| `s` | the picker's state, as begin left it |
| `st` | the style being chosen, of which a plain color is the text color |
| `whole` | a style is chosen, both colors and attributes, not one color |
| `pal` | the theme's colors |
| `was` | what the setting was before the popup opened |
| `first` | what it is by default |

