[mide](../README.md) / [ui](README.md) / **search**

# mide.ui.search

find and replace in the document being worked on

the find bar's text is looked for from the cursor, ignoring case unless it holds a
capital, and a match is the selection, so replacing is an edit like any other.

Source: [`src/ui/search.mach`](../../../src/ui/search.mach)

| Functions | |
| :--- | :--- |
| [`open`](#open) | open the find bar on the document being worked on, with what to replace by when arg is not 0 |
| [`seek`](#seek) | select the next place the find bar's text occurs |
| [`matches`](#matches) | where the find bar's text occurs in a document, while the bar is open on it |
| [`step`](#step) | go to the next match, or the previous when arg is not 0 |
| [`replace_one`](#replace_one) | replace the selected match and move to the next |
| [`replace_all`](#replace_all) | replace every match in the document |

---

## Functions

### open

```mach
pub fun open(a: *App, arg: i64)
```

open the find bar on the document being worked on, with what to replace by when arg is not 0

### seek

```mach
pub fun seek(a: *App, from: Pos, back: bool) bool
```

select the next place the find bar's text occurs

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `from` | where to look from |
| `back` | look toward the start |
| **returns** | whether it occurs at all |

### matches

```mach
pub fun matches(a: *App, d: *Doc, out: *Vector[Pos])
```

where the find bar's text occurs in a document, while the bar is open on it

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `d` | the document |
| `out` | receives where each match starts |

### step

```mach
pub fun step(a: *App, arg: i64)
```

go to the next match, or the previous when arg is not 0

### replace_one

```mach
pub fun replace_one(a: *App)
```

replace the selected match and move to the next

| Parameter | |
| :--- | :--- |
| `a` | the app |

### replace_all

```mach
pub fun replace_all(a: *App, arg: i64)
```

replace every match in the document

