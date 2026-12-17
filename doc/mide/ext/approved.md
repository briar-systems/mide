[mide](../README.md) / [ext](README.md) / **approved**

# mide.ext.approved

approved.toml: what a person on this machine agreed an extension may do

    ["briar-systems/lua"]
    runs = ["lua", "lua-language-server", "stylua"]

it is kept in the machine's cache, never beside the settings, so it does not travel with
them. the editor writes it as an install or an update a person agreed to lands, and a pin
of extensions.lock installs with no question only when this record covers it.

Source: [`src/ext/approved.mach`](../../../src/ext/approved.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Grant`](#grant) | `rec` | what was agreed for one extension |

| Functions | |
| :--- | :--- |
| [`grant_dnit`](#grant_dnit) | |
| [`grants_dnit`](#grants_dnit) | let go of every grant |
| [`path`](#path) | the record's file, owned, or nil when no home is known |
| [`covers`](#covers) | whether an extension was agreed to here with every program it would start |
| [`give`](#give) | note that an extension was agreed to with the programs it may start, beside what was before |
| [`parse_text`](#parse_text) | read a record's text, leaving out what is not a grant |
| [`read`](#read) | read the record, which need not be there |
| [`text`](#text) | the text of a record, its grants in the order given |
| [`write`](#write) | write the record whole, in place of what it held |

---

## Types

### Grant

```mach
pub rec Grant {
    id:   str;
    runs: Vector[str];
}
```

what was agreed for one extension

| Field | Type | |
| :--- | :--- | :--- |
| `id` | `str` | its id, account/name |
| `runs` | `Vector[str]` | the programs it may start |

## Functions

### grant_dnit

```mach
pub fun grant_dnit(g: *Grant)
```

### grants_dnit

```mach
pub fun grants_dnit(v: *Vector[Grant])
```

let go of every grant

### path

```mach
pub fun path() str
```

the record's file, owned, or nil when no home is known

### covers

```mach
pub fun covers(grants: *Vector[Grant], id: str, runs: *Vector[str]) bool
```

whether an extension was agreed to here with every program it would start

| Parameter | |
| :--- | :--- |
| `grants` | the record |
| `id` | the extension's id |
| `runs` | the programs its pin may start |

### give

```mach
pub fun give(grants: *Vector[Grant], id: str, runs: *Vector[str])
```

note that an extension was agreed to with the programs it may start, beside what was before

| Parameter | |
| :--- | :--- |
| `grants` | the record |
| `id` | the extension's id |
| `runs` | the programs, copied |

### parse_text

```mach
pub fun parse_text(text: *u8, n: usize, out: *Vector[Grant]) bool
```

read a record's text, leaving out what is not a grant

| Parameter | |
| :--- | :--- |
| `text` | its bytes |
| `n` | how many |
| `out` | receives each grant, owned |
| **returns** | whether the text is TOML |

### read

```mach
pub fun read(out: *Vector[Grant])
```

read the record, which need not be there

| Parameter | |
| :--- | :--- |
| `out` | receives each grant, owned |

### text

```mach
pub fun text(grants: *Vector[Grant], out: *Bytes)
```

the text of a record, its grants in the order given

### write

```mach
pub fun write(grants: *Vector[Grant]) bool
```

write the record whole, in place of what it held

| Parameter | |
| :--- | :--- |
| `grants` | every grant |
| **returns** | whether it was written |

