[mide](../README.md) / [ext](README.md) / **lock**

# mide.ext.lock

extensions.lock: what is installed, each at the pin it was installed at

    ["briar-systems/lua"]
    registry = "https://github.com/briar-systems/mide-ext"
    source   = "https://github.com/briar-systems/mide-ext-lua"
    tag      = "v0.1.1"
    commit   = "baa67d922bf3e8940c96a5d698b6d0eda1067fe0"
    hash     = "sha256:3ee30ecd..."
    mide     = "0.3.0"
    runs     = ["lua", "lua-language-server", "stylua"]

it is kept beside the settings and written by the editor as it installs, brings up to
date and removes. a settings folder that has one installs exactly its pins where they
are missing, so the same extensions follow the settings to another machine. one
installed from a repository with no index has no registry and no tag.

Source: [`src/ext/lock.mach`](../../../src/ext/lock.mach)

| Functions | |
| :--- | :--- |
| [`path`](#path) | the lock's file, owned, or nil when no settings folder is known |
| [`parse_text`](#parse_text) | read a lock's text |
| [`read`](#read) | read the lock, which need not be there |
| [`text`](#text) | the text of a lock, its pins in the order given |
| [`write`](#write) | write the lock whole, in place of what it held |

---

## Functions

### path

```mach
pub fun path() str
```

the lock's file, owned, or nil when no settings folder is known

### parse_text

```mach
pub fun parse_text(text: *u8, n: usize, out: *Vector[Entry], why: *Bytes) bool
```

read a lock's text

| Parameter | |
| :--- | :--- |
| `text` | its bytes |
| `n` | how many |
| `out` | receives each pin, owned |
| `why` | receives a line for each table that is not one |
| **returns** | whether the text is TOML |

### read

```mach
pub fun read(out: *Vector[Entry], why: *Bytes) bool
```

read the lock, which need not be there

| Parameter | |
| :--- | :--- |
| `out` | receives each pin, owned |
| `why` | receives what in it is not a pin |
| **returns** | whether it is TOML, or is not there |

### text

```mach
pub fun text(pins: *Vector[Entry], out: *Bytes)
```

the text of a lock, its pins in the order given

### write

```mach
pub fun write(pins: *Vector[Entry]) bool
```

write the lock whole, in place of what it held

| Parameter | |
| :--- | :--- |
| `pins` | every pin |
| **returns** | whether it was written |

