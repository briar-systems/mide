[mide](../README.md) / [base](README.md) / **paths**

# mide.base.paths

paths as text by the host's rules, which are std.types.path's: making one absolute, and
naming one for a reader

a path mide builds is spelled with the host's own separator, as std builds them, while one
it is given may use any the host reads, so a portable relative name as "../extensions"
works everywhere.

Source: [`src/base/paths.mach`](../../../src/base/paths.mach)

| Functions | |
| :--- | :--- |
| [`absolute`](#absolute) | a path as an absolute one with no  |
| [`append`](#append) | append a name to a path with one host separator between them |
| [`leaf`](#leaf) | the last segment of a path, or the whole of a path that is only a root |
| [`within`](#within) | whether a path is a folder or lies inside it |
| [`under`](#under) | a path as it reads under a folder: what follows the folder when it is inside, else whole |

---

## Functions

### absolute

```mach
pub fun absolute(base: str, p: str) str
```

a path as an absolute one with no . or .. in it, owned by the caller

| Parameter | |
| :--- | :--- |
| `base` | what a relative path is under, or nil for the working directory |
| `p` | the path |
| **returns** | the absolute path, spelled with the host's separator |

### append

```mach
pub fun append(out: *Bytes, name: str)
```

append a name to a path with one host separator between them

| Parameter | |
| :--- | :--- |
| `out` | the path, or empty for the name alone |
| `name` | what goes under it |

### leaf

```mach
pub fun leaf(p: str) str
```

the last segment of a path, or the whole of a path that is only a root

### within

```mach
pub fun within(base: str, p: str) bool
```

whether a path is a folder or lies inside it

| Parameter | |
| :--- | :--- |
| `base` | the folder |
| `p` | the path |

### under

```mach
pub fun under(base: str, p: str) str
```

a path as it reads under a folder: what follows the folder when it is inside, else whole

| Parameter | |
| :--- | :--- |
| `base` | the folder, or nil |
| `p` | the path |
| **returns** | the name, borrowed from p |

## Forwards

| Name | Kind | From | |
| :--- | :--- | :--- | :--- |
| `is_abs` |  | `std.types.path.is_abs` |  |
| `is_separator` |  | `std.types.path.is_separator` |  |
| `is_root` |  | `std.types.path.is_root` |  |
| `separator` |  | `std.types.path.separator` |  |

