[mide](../README.md) / [ext](README.md) / **file**

# mide.ext.file

what a script reads of files: mide.file

Source: [`src/ext/file.mach`](../../../src/ext/file.mach)

| Functions | |
| :--- | :--- |
| [`bind`](#bind) | supply what mide.file declares |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `SOURCE` | `[_]u8` |  | the declarations a script sees as mide.file |
| `MOST` | `usize` | `16 << 20` | the most bytes one read gives |

## Functions

### bind

```mach
pub fun bind(m: *mevl.vm.Vm)
```

supply what mide.file declares

