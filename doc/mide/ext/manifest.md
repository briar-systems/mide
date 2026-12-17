[mide](../README.md) / [ext](README.md) / **manifest**

# mide.ext.manifest

an extension's manifest: extension.toml in its folder

    id      = "git"
    name    = "Git"
    version = "0.1.0"
    about   = "a panel of what changed, to stage and commit from"
    api     = 1
    runs    = ["git"]

it says what the extension is before any of its program runs, and above all which
programs it may start, which a person can read before they let it.

Source: [`src/ext/manifest.mach`](../../../src/ext/manifest.mach)

| Functions | |
| :--- | :--- |
| [`read`](#read) | read an extension's manifest over what is known of it |

---

## Functions

### read

```mach
pub fun read(x: *Ext) bool
```

read an extension's manifest over what is known of it

| Parameter | |
| :--- | :--- |
| `x` | the extension |
| **returns** | whether it has one this editor can load. when not, said holds why |

