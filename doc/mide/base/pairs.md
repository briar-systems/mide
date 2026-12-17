[mide](../README.md) / [base](README.md) / **pairs**

# mide.base.pairs

a map of text to text, as a settings table of strings holds it: each key once, in the
order the keys were first set

Source: [`src/base/pairs.mach`](../../../src/base/pairs.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Pair`](#pair) | `rec` | one key and what it maps to |

| Functions | |
| :--- | :--- |
| [`make`](#make) | an empty map |
| [`find`](#find) | the place of a key, or NONE |
| [`get`](#get) | what a key maps to, or nil |
| [`put`](#put) | map a key to a value, in its place when it is there already, else at the end |
| [`remove`](#remove) | take the pair at a place out |
| [`clear`](#clear) | take every pair out, the map kept |
| [`free`](#free) | release the map |
| [`copy`](#copy) | an owned copy of a map |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `usize` | `0 - 1` | no place |

## Types

### Pair

```mach
pub rec Pair {
    key:   str;
    value: str;
}
```

one key and what it maps to

| Field | Type | |
| :--- | :--- | :--- |
| `key` | `str` | the key, owned |
| `value` | `str` | its value, owned |

## Functions

### make

```mach
pub fun make() Vector[Pair]
```

an empty map

### find

```mach
pub fun find(m: *Vector[Pair], key: str) usize
```

the place of a key, or NONE

### get

```mach
pub fun get(m: *Vector[Pair], key: str) str
```

what a key maps to, or nil

### put

```mach
pub fun put(m: *Vector[Pair], key: str, value: str)
```

map a key to a value, in its place when it is there already, else at the end

| Parameter | |
| :--- | :--- |
| `m` | the map |
| `key` | the key, copied |
| `value` | the value, copied |

### remove

```mach
pub fun remove(m: *Vector[Pair], at: usize)
```

take the pair at a place out

### clear

```mach
pub fun clear(m: *Vector[Pair])
```

take every pair out, the map kept

### free

```mach
pub fun free(m: *Vector[Pair])
```

release the map

### copy

```mach
pub fun copy(m: *Vector[Pair]) Vector[Pair]
```

an owned copy of a map

