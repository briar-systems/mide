[mide](../README.md) / [ext](README.md) / **read**

# mide.ext.read

reading what a script hands over: the fields of a record as the editor's own types

Source: [`src/ext/read.mach`](../../../src/ext/read.mach)

| Functions | |
| :--- | :--- |
| [`text`](#text) | a field that is text, as the vm holds it, good until the next call into the vm |
| [`arg_text`](#arg_text) | an argument that is text, as the vm holds it |
| [`value_text`](#value_text) | a value that is text, as the vm holds it |
| [`size`](#size) | the length of a text in bytes, 0 for nil |
| [`byte`](#byte) | the first byte of a field that is text, 0 for none |
| [`flag`](#flag) | |
| [`count`](#count) | a field that is a whole number no less than 0 and no more than a most |
| [`len`](#len) | how many items a field that is an array has |
| [`item`](#item) | one item of a field that is an array |
| [`item_text`](#item_text) | one item of a field that is an array of text |

---

## Functions

### text

```mach
pub fun text(m: *mevl.vm.Vm, of: mevl.vm.Value, key: str) str
```

a field that is text, as the vm holds it, good until the next call into the vm. never nil

### arg_text

```mach
pub fun arg_text(c: *mevl.vm.Call, i: u32) str
```

an argument that is text, as the vm holds it. never nil

### value_text

```mach
pub fun value_text(v: mevl.vm.Value) str
```

a value that is text, as the vm holds it. never nil

### size

```mach
pub fun size(s: str) usize
```

the length of a text in bytes, 0 for nil

### byte

```mach
pub fun byte(m: *mevl.vm.Vm, of: mevl.vm.Value, key: str) u8
```

the first byte of a field that is text, 0 for none

### flag

```mach
pub fun flag(m: *mevl.vm.Vm, of: mevl.vm.Value, key: str) bool
```

### count

```mach
pub fun count(m: *mevl.vm.Vm, of: mevl.vm.Value, key: str, most: usize) usize
```

a field that is a whole number no less than 0 and no more than a most

### len

```mach
pub fun len(m: *mevl.vm.Vm, of: mevl.vm.Value, key: str) usize
```

how many items a field that is an array has

### item

```mach
pub fun item(m: *mevl.vm.Vm, of: mevl.vm.Value, key: str, i: usize) mevl.vm.Value
```

one item of a field that is an array

### item_text

```mach
pub fun item_text(m: *mevl.vm.Vm, of: mevl.vm.Value, key: str, i: usize) str
```

one item of a field that is an array of text. never nil

