[mide](../README.md) / [ext](README.md) / **manifest**

# mide.ext.manifest

an extension's manifest: extension.toml in its folder

    id      = "git"
    name    = "Git"
    version = "0.1.0"
    about   = "a panel of what changed, to stage and commit from"
    mide    = "0.3.0"
    runs    = ["git"]

it says what the extension is before any of its program runs, the least mide it runs on,
and above all which programs it may start, which a person can read before they let it.
the first manifests said api = 1 or api = "1.1" in place of mide, which still load.

Source: [`src/ext/manifest.mach`](../../../src/ext/manifest.mach)

Uses types from [`mide.base.mem`](../base/mem.md), [`mide.ext.host`](host.md).

| Functions | |
| :--- | :--- |
| [`release`](#release) | the least mide a table of a manifest, an index's entry or a lock's pin names: its mide, or for one written before there was one its api, 1 or "1.0" read as what 0.1.0 gave and "1.1" as what 0.2.0 did |
| [`read`](#read) | read an extension's manifest over what is known of it |

---

## Functions

### release

```mach
pub fun release(t: *toml.value.Table, out: *mide.ext.host.Version, why: *mide.base.mem.Bytes) bool
```

the least mide a table of a manifest, an index's entry or a lock's pin names: its mide, or
for one written before there was one its api, 1 or "1.0" read as what 0.1.0 gave and "1.1"
as what 0.2.0 did

| Parameter | |
| :--- | :--- |
| `t` | the table |
| `out` | receives the release |
| `why` | receives why there is none |
| **returns** | whether it names one |

### read

```mach
pub fun read(x: *Ext) bool
```

read an extension's manifest over what is known of it

| Parameter | |
| :--- | :--- |
| `x` | the extension |
| **returns** | whether it has one this editor can load. when not, said holds why |

