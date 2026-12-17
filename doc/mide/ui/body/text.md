[mide](../../README.md) / [ui](../README.md) / [body](README.md) / **text**

# mide.ui.body.text

a popup's body that takes a line of text, with why it is not taken under it

Source: [`src/ui/body/text.mach`](../../../../src/ui/body/text.mach)

Uses types from [`mide.ui.popup`](../popup.md).

| Type | | |
| :--- | :--- | :--- |
| [`Text`](#text) | `rec` | a text being typed |

| Functions | |
| :--- | :--- |
| [`begin`](#begin) | start on a text |
| [`body`](#body) | draw the field and why what is typed is not taken |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `CAP` | `usize` | `512` | bytes a text holds |
| `HEIGHT` | `i32` | `3` | the rows the body takes |

## Types

### Text

```mach
pub rec Text {
    data: [CAP]u8;
    text: loom.widgets.field.Text;
    why:  Bytes;
}
```

a text being typed

| Field | Type | |
| :--- | :--- | :--- |
| `data` | `[CAP]u8` | the typed bytes |
| `text` | `loom.widgets.field.Text` | the field |
| `why` | `Bytes` | why what is typed is not taken, empty when it is, kept by the caller |

## Functions

### begin

```mach
pub fun begin(b: *Text, s: *u8, n: usize)
```

start on a text

### body

```mach
pub fun body(u: *loom.core.ui.Ui, p: *mide.ui.popup.Popup, b: *Text, hint: str) bool
```

draw the field and why what is typed is not taken

| Parameter | |
| :--- | :--- |
| `u` | the ui |
| `p` | the popup it is the body of, confirmed by enter in the field |
| `b` | the text |
| `hint` | shown under the field while nothing is wrong, or nil |
| **returns** | whether the text changed this frame, for the caller to check it again |

