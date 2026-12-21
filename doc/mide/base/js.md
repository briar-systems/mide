[mide](../README.md) / [base](README.md) / **js**

# mide.base.js

json as the editor speaks it: reading a parsed message and writing one

reading is nil-safe, so a chain of lookups into a message needs one check at its end: a
missing member is nil, and nil reads as nothing, zero, false or the empty string.
writing appends to bytes and places its own commas, so a message is written in the
order it reads.

Source: [`src/base/js.mach`](../../../src/base/js.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Doc`](#doc) | `def` | a parsed message, which owns every value in it |
| [`Value`](#value) | `def` | a value of a message, which lasts as long as its message |

| Functions | |
| :--- | :--- |
| [`read`](#read) | parse a message |
| [`free`](#free) | release a parsed message and every value in it |
| [`root`](#root) | the value a message is |
| [`get`](#get) | an object's member, or nil |
| [`at`](#at) | an array's element or an object's value by index, or nil |
| [`key_text`](#key_text) | append an object's key by index, as it was written |
| [`count`](#count) | how many children a value has |
| [`int`](#int) | a number, 0 for anything else |
| [`truth`](#truth) | a true, false for anything else |
| [`is_null`](#is_null) | whether a value is there and is null |
| [`is_list`](#is_list) | whether a value is there and is a list |
| [`is_object`](#is_object) | whether a value is there and is an object |
| [`is_text`](#is_text) | whether a value is there and is a string |
| [`text`](#text) | append a string's text, its escapes resolved |
| [`said`](#said) | append a value as it is written to be compared: a string's text, true or false, a whole number |
| [`dup`](#dup) | a string's text as an owned str, empty for anything else |
| [`open`](#open) | begin an object or an array |
| [`close`](#close) | end an object or an array |
| [`str_n`](#str_n) | write n bytes as a string |
| [`string`](#string) | write a string |
| [`key`](#key) | write a member's key, its value to follow |
| [`num`](#num) | write a number |
| [`flag`](#flag) | write true or false |
| [`raw`](#raw) | write json text as it stands |
| [`raw_n`](#raw_n) | write n bytes of json text as they stand |

---

## Types

### Doc

```mach
pub def Doc: json.value.Document
```

a parsed message, which owns every value in it

### Value

```mach
pub def Value: json.value.Value
```

a value of a message, which lasts as long as its message

## Functions

### read

```mach
pub fun read(src: *u8, n: usize, out: *Doc) bool
```

parse a message

| Parameter | |
| :--- | :--- |
| `src` | its bytes |
| `n` | how many |
| `out` | receives the message, released with free |
| **returns** | whether it is json |

### free

```mach
pub fun free(d: *Doc)
```

release a parsed message and every value in it

### root

```mach
pub fun root(d: *Doc) *Value
```

the value a message is

### get

```mach
pub fun get(v: *Value, key: str) *Value
```

an object's member, or nil

### at

```mach
pub fun at(v: *Value, i: usize) *Value
```

an array's element or an object's value by index, or nil

### key_text

```mach
pub fun key_text(v: *Value, i: usize, out: *Bytes)
```

append an object's key by index, as it was written

### count

```mach
pub fun count(v: *Value) usize
```

how many children a value has

### int

```mach
pub fun int(v: *Value) i64
```

a number, 0 for anything else

### truth

```mach
pub fun truth(v: *Value) bool
```

a true, false for anything else

### is_null

```mach
pub fun is_null(v: *Value) bool
```

whether a value is there and is null

### is_list

```mach
pub fun is_list(v: *Value) bool
```

whether a value is there and is a list

### is_object

```mach
pub fun is_object(v: *Value) bool
```

whether a value is there and is an object

### is_text

```mach
pub fun is_text(v: *Value) bool
```

whether a value is there and is a string

### text

```mach
pub fun text(v: *Value, out: *Bytes)
```

append a string's text, its escapes resolved

### said

```mach
pub fun said(v: *Value, out: *Bytes)
```

append a value as it is written to be compared: a string's text, true or false, a whole number

### dup

```mach
pub fun dup(v: *Value) str
```

a string's text as an owned str, empty for anything else

### open

```mach
pub fun open(b: *Bytes, c: u8)
```

begin an object or an array

| Parameter | |
| :--- | :--- |
| `b` | the message |
| `c` | { or [ |

### close

```mach
pub fun close(b: *Bytes, c: u8)
```

end an object or an array

| Parameter | |
| :--- | :--- |
| `b` | the message |
| `c` | } or ] |

### str_n

```mach
pub fun str_n(b: *Bytes, s: *u8, n: usize)
```

write n bytes as a string

### string

```mach
pub fun string(b: *Bytes, s: str)
```

write a string

### key

```mach
pub fun key(b: *Bytes, k: str)
```

write a member's key, its value to follow

### num

```mach
pub fun num(b: *Bytes, v: i64)
```

write a number

### flag

```mach
pub fun flag(b: *Bytes, v: bool)
```

write true or false

### raw

```mach
pub fun raw(b: *Bytes, s: str)
```

write json text as it stands

### raw_n

```mach
pub fun raw_n(b: *Bytes, s: *u8, n: usize)
```

write n bytes of json text as they stand

