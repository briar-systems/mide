[mide](../README.md) / [base](README.md) / **ids**

# mide.base.ids

the words extensions are named by, and the entries of the list of folders being written

the settings check an entry of [extensions] dev as it is typed and the extension loader
reads the same entry, so both go by these rules and neither keeps a copy of them.

Source: [`src/base/ids.mach`](../../../src/base/ids.mach)

| Functions | |
| :--- | :--- |
| [`word`](#word) | whether a word is a part of an id: lowercase letters, digits, dashes and underscores, as a folder can be named |
| [`dev`](#dev) | read an entry of the list of folders extensions are loaded from as they are written |

---

## Functions

### word

```mach
pub fun word(w: str) bool
```

whether a word is a part of an id: lowercase letters, digits, dashes and underscores, as a
folder can be named

### dev

```mach
pub fun dev(entry: str, path: *str, account: *Bytes) bool
```

read an entry of the list of folders extensions are loaded from as they are written

| Parameter | |
| :--- | :--- |
| `entry` | the entry: an absolute path, or account=path |
| `path` | receives the path, borrowed from the entry |
| `account` | receives the account it names, left empty when it names none |
| **returns** | whether it is one of those |

