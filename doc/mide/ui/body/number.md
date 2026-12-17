[mide](../../README.md) / [ui](../README.md) / [body](README.md) / **number**

# mide.ui.body.number

a popup's body that takes a whole number between two bounds

the bounds are shown over the field, the arrows step the number and keep it within them,
and what is typed is read as it is typed, with why it is not taken shown under it.

Source: [`src/ui/body/number.mach`](../../../../src/ui/body/number.mach)

Uses types from [`mide.ui.popup`](../popup.md).

| Type | | |
| :--- | :--- | :--- |
| [`Number`](#number) | `rec` | a number being typed |

| Functions | |
| :--- | :--- |
| [`read`](#read) | read a whole number from typed text and hold it to its bounds |
| [`begin`](#begin) | start on a number |
| [`keys`](#keys) | name the keys the body takes |
| [`body`](#body) | draw the bounds, the field and why what is typed is not taken |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `HEIGHT` | `i32` | `4` | the rows the body takes |

## Types

### Number

```mach
pub rec Number {
    data: [CAP]u8;
    text: loom.widgets.field.Text;
    why:  Bytes;
}
```

a number being typed

| Field | Type | |
| :--- | :--- | :--- |
| `data` | `[CAP]u8` | the typed bytes |
| `text` | `loom.widgets.field.Text` | the field |
| `why` | `Bytes` | why what is typed is not taken, empty when it is |

## Functions

### read

```mach
pub fun read(s: *u8, n: usize, lo: i64, hi: i64, out: *i64, why: *Bytes) bool
```

read a whole number from typed text and hold it to its bounds

| Parameter | |
| :--- | :--- |
| `s` | the text |
| `n` | its length |
| `lo` | the least it may be |
| `hi` | the most it may be |
| `out` | receives the number |
| `why` | receives why it is not taken |
| **returns** | whether it is taken |

### begin

```mach
pub fun begin(b: *Number, v: i64)
```

start on a number

### keys

```mach
pub fun keys(out: *mide.ui.popup.Keys)
```

name the keys the body takes

### body

```mach
pub fun body(u: *loom.core.ui.Ui, p: *mide.ui.popup.Popup, b: *Number, lo: i64, hi: i64, out: *i64) bool
```

draw the bounds, the field and why what is typed is not taken

| Parameter | |
| :--- | :--- |
| `u` | the ui |
| `p` | the popup it is the body of, confirmed by enter in the field |
| `b` | the number |
| `lo` | the least it may be |
| `hi` | the most it may be |
| `out` | receives the number when it is taken |
| **returns** | whether what is typed is taken |

