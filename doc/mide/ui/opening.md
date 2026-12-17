[mide](../README.md) / [ui](README.md) / **opening**

# mide.ui.opening

File: Open With...: a file opened in the opener a person picks, or as text, and the pick
kept as a pattern of [files] open_with when they say so

the openers offered are those that can open the file whatever it would be chosen for:
those whose patterns fit its name, then those that take binary files. the file the palette
means is the one the tab with the keyboard shows, and the file tree's menu means its entry.
what shows the file in that tab gives way to the one picked. keeping it writes the file's
extension as a pattern, *.bin, to the person's settings or the folder's.

Source: [`src/ui/opening.mach`](../../../src/ui/opening.mach)

| Functions | |
| :--- | :--- |
| [`declare`](#declare) | add Open With to the table, which cannot name it itself: it reaches the views |

---

## Functions

### declare

```mach
pub fun declare()
```

add Open With to the table, which cannot name it itself: it reaches the views

