[mide](../README.md) / [text](README.md) / **diff**

# mide.text.diff

replace a range of a document with new text, touching only what differs

a formatter answers with a whole file, most of it unchanged. replacing the lot would put
every cursor, breakpoint and mark in it at its start. so the old and the new text are
walked line by line, only the runs of lines that differ are replaced, and each of those
is cut down again to the bytes that differ.

Source: [`src/text/diff.mach`](../../../src/text/diff.mach)

| Functions | |
| :--- | :--- |
| [`replace`](#replace) | replace a range with new text by changing only the lines that differ |

---

## Functions

### replace

```mach
pub fun replace(d: *Doc, from: Pos, to: Pos, text: *u8, n: usize) usize
```

replace a range with new text by changing only the lines that differ

| Parameter | |
| :--- | :--- |
| `d` | the document |
| `from` | where the range starts |
| `to` | where it ends, not before from |
| `text` | what goes in its place |
| `n` | its length in bytes |
| **returns** | how many changes were made, none when the text is what was there |

