[mide](../README.md) / [ext](README.md) / **tune**

# mide.ext.tune

what a script does with settings: mide.setting

Source: [`src/ext/tune.mach`](../../../src/ext/tune.mach)

| Functions | |
| :--- | :--- |
| [`strs`](#strs) | an empty list of text for a list setting: a []str when the program names that type, so it can be held as one, and a []any to a program that never names it |
| [`bind`](#bind) | supply what mide.setting declares |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `SOURCE` | `[_]u8` |  | the declarations a script sees as mide.setting |

## Functions

### strs

```mach
pub fun strs(x: *Ext) mevl.vm.Value
```

an empty list of text for a list setting: a []str when the program names that type, so
it can be held as one, and a []any to a program that never names it

### bind

```mach
pub fun bind(m: *mevl.vm.Vm)
```

supply what mide.setting declares

