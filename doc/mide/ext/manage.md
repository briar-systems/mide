[mide](../README.md) / [ext](README.md) / **manage**

# mide.ext.manage

extensions as a person sees them

which there are and what each says, loading one again when its files change, and getting
them from the indexes the settings name. each index is a git repository of pins, kept as
a copy beside the settings and brought up to date in the background as the editor
starts and once a day while it is open, unless the settings say not to. an extension is
installed from its own repository at the commit its pin names, once its files hash to what
the pin says and its manifest starts no program the pin does not name. what is installed
is kept in extensions.lock, which installs the same pins where they are missing. every
window of the editor shares that file, so each reads it again when another wrote it.

all of it is done in the Extensions view, which lists what is installed and what the
indexes have besides. the list and what each extension is are kept here, and the view
only draws them and runs the commands declared here, each on the extension it has picked.

Source: [`src/ext/manage.mach`](../../../src/ext/manage.mach)

Uses types from [`mide.ext.fetch`](fetch.md).

| Type | | |
| :--- | :--- | :--- |
| [`Index`](#index) | `rec` | an index as it was last read |
| [`Item`](#item) | `rec` | one extension as the view lists it: one installed, or one an index has that is not |

| Functions | |
| :--- | :--- |
| [`describe`](#describe) | say what an extension is and what it adds |
| [`adds`](#adds) | say what an extension adds, a line for each thing, its kind first |
| [`has_settings`](#has_settings) | whether an extension declares settings of its own |
| [`pin_of`](#pin_of) | the pin of an id in the lock, or nil |
| [`entry`](#entry) | the entry of an id in the indexes, or nil |
| [`installed`](#installed) | the installed copy a dev extension of an id is loaded in place of, or nil |
| [`index_name`](#index_name) | the name of an index, the last part of its url, owned |
| [`item_dnit`](#item_dnit) | let go of what an item owns |
| [`waits`](#waits) | whether an item is installed and has a newer pin this mide can take |
| [`waiting`](#waiting) | how many extensions wait to be brought up to date, those being fetched left out |
| [`lacking`](#lacking) | what the indexes leave to say where a list they fill is empty: that none is set, that one is being read, was not read yet or could not be, or nil when every one was read |
| [`arrange`](#arrange) | load the extensions installed and those of [extensions] dev, each id from one place |
| [`reading`](#reading) | whether an index is being read |
| [`installable`](#installable) | whether the entry of an id can be installed by this editor |
| [`gained`](#gained) | the programs a pin names that an extension may not now start, appended with commas between |
| [`updatable`](#updatable) | whether an installed extension can be brought to its index's newer pin |
| [`removable`](#removable) | whether an installed extension can be removed here |
| [`pick`](#pick) | the id of the extension the view is on, which its commands act on |
| [`picked_id`](#picked_id) | the extension the view is on, as an id, "" when it is on none |
| [`settle`](#settle) | move what an earlier editor installed into the folders this one loads from |
| [`agreed_here`](#agreed_here) | whether a person on this machine agreed an extension may start every program of a list |
| [`declare`](#declare) | add the commands, before any extension loads, so none takes their names |
| [`begin`](#begin) | watch what is loaded, say what did not load, install what the lock has that is missing, and read the indexes in the background |
| [`tick`](#tick) | load again the extensions whose files changed, and go on with what is being fetched |
| [`end`](#end) | wait for what is being fetched as the editor ends, and let it go |

---

## Variables

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `items` | `Vector[Item]` |  | what the view lists, made again as anything in it changes |
| `indexes` | `Vector[Index]` |  | the indexes the settings name, as each was last read |
| `rev` | `u64` | `0` | counts every change to items and indexes |

## Types

### Index

```mach
pub rec Index {
    url: str;
    job: *mide.ext.fetch.Job;
    at:  i64;
    why: Bytes;
}
```

an index as it was last read

| Field | Type | |
| :--- | :--- | :--- |
| `url` | `str` | where it is, owned |
| `job` | `*mide.ext.fetch.Job` | its fetch, or nil when none is under way |
| `at` | `i64` | when it was last read, as clock.now has it, or 0 when it has not been |
| `why` | `Bytes` | why its last read failed, empty when it did not |

### Item

```mach
pub rec Item {
    id:      str;
    account: str;
    name:    str;
    title:   str;
    version: str;
    about:   str;
    x:       *Ext;
    failed:  bool;
    dev:     str;
    to:      str;
    gains:   str;
    url:     bool;
    index:   str;
    needs:   bool;
    busy:    bool;
}
```

one extension as the view lists it: one installed, or one an index has that is not. its
texts are owned, and empty where they say nothing

| Field | Type | |
| :--- | :--- | :--- |
| `id` | `str` | account/name |
| `account` | `str` | whose it is |
| `name` | `str` | its name, without the account |
| `title` | `str` | what it calls itself, its name where it says nothing |
| `version` | `str` | its version as installed, or the tag its index pins |
| `about` | `str` | what it does, in a line |
| `x` | `*Ext` | the extension, or nil when it is not installed |
| `failed` | `bool` | it did not load |
| `dev` | `str` | the path [extensions] dev loads it by |
| `to` | `str` | the tag of the newer pin its index has |
| `gains` | `str` | the programs that pin starts that it may not now, parted by commas |
| `url` | `bool` | it was installed from a repository no index names |
| `index` | `str` | the name of the index it is from, when that is not the first |
| `needs` | `bool` | the pin it would install needs a newer mide than this one |
| `busy` | `bool` | it is being fetched |

## Functions

### describe

```mach
pub fun describe(x: *Ext, b: *Bytes)
```

say what an extension is and what it adds

| Parameter | |
| :--- | :--- |
| `x` | the extension |
| `b` | receives the text |

### adds

```mach
pub fun adds(x: *Ext, b: *Bytes, lead: str)
```

say what an extension adds, a line for each thing, its kind first

| Parameter | |
| :--- | :--- |
| `x` | the extension |
| `b` | receives the lines |
| `lead` | what goes before each line |

### has_settings

```mach
pub fun has_settings(x: *Ext) bool
```

whether an extension declares settings of its own

### pin_of

```mach
pub fun pin_of(id: str) *Entry
```

the pin of an id in the lock, or nil

### entry

```mach
pub fun entry(id: str) *Entry
```

the entry of an id in the indexes, or nil

### installed

```mach
pub fun installed(id: str) *Ext
```

the installed copy a dev extension of an id is loaded in place of, or nil

### index_name

```mach
pub fun index_name(url: str) str
```

the name of an index, the last part of its url, owned

### item_dnit

```mach
pub fun item_dnit(it: *Item)
```

let go of what an item owns

### waits

```mach
pub fun waits(it: *Item) bool
```

whether an item is installed and has a newer pin this mide can take

### waiting

```mach
pub fun waiting() usize
```

how many extensions wait to be brought up to date, those being fetched left out

### lacking

```mach
pub fun lacking() str
```

what the indexes leave to say where a list they fill is empty: that none is set, that one
is being read, was not read yet or could not be, or nil when every one was read

### arrange

```mach
pub fun arrange(a: *App, folders: *Vector[str], fresh: bool)
```

load the extensions installed and those of [extensions] dev, each id from one place

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `folders` | [extensions] dev, as the settings have it |
| `fresh` | start again what is running already, where false starts what is not and puts away what dev no longer names |

### reading

```mach
pub fun reading() bool
```

whether an index is being read

### installable

```mach
pub fun installable(id: str, why: *Bytes) bool
```

whether the entry of an id can be installed by this editor

| Parameter | |
| :--- | :--- |
| `id` | the id |
| `why` | receives why not |

### gained

```mach
pub fun gained(x: *Ext, e: *Entry, out: *Bytes) bool
```

the programs a pin names that an extension may not now start, appended with commas between

### updatable

```mach
pub fun updatable(x: *Ext, why: *Bytes) bool
```

whether an installed extension can be brought to its index's newer pin

| Parameter | |
| :--- | :--- |
| `x` | the extension, or nil when none is installed |
| `why` | receives why not |

### removable

```mach
pub fun removable(x: *Ext, why: *Bytes) bool
```

whether an installed extension can be removed here

| Parameter | |
| :--- | :--- |
| `x` | the extension, or nil when none is installed |
| `why` | receives why not |

### pick

```mach
pub fun pick(id: str)
```

the id of the extension the view is on, which its commands act on

### picked_id

```mach
pub fun picked_id() str
```

the extension the view is on, as an id, "" when it is on none

### settle

```mach
pub fun settle(home: str)
```

move what an earlier editor installed into the folders this one loads from

one kept as \<home>/\<name> came from the registry before ids had accounts, and every
extension the registry had then is briar-systems', so it goes to \<home>/briar-systems/\<name>
and its index's pin brings it up to date. one a person put there by hand is left, and
said as it is not loaded. the registry's old clone beside the settings goes, and so does
the cache once kept there, which the host's cache folder holds now.

| Parameter | |
| :--- | :--- |
| `home` | the extensions folder |

### agreed_here

```mach
pub fun agreed_here(id: str, runs: *Vector[str]) bool
```

whether a person on this machine agreed an extension may start every program of a list

### declare

```mach
pub fun declare()
```

add the commands, before any extension loads, so none takes their names

### begin

```mach
pub fun begin(a: *App)
```

watch what is loaded, say what did not load, install what the lock has that is missing,
and read the indexes in the background

| Parameter | |
| :--- | :--- |
| `a` | the app |

### tick

```mach
pub fun tick(a: *App)
```

load again the extensions whose files changed, and go on with what is being fetched

| Parameter | |
| :--- | :--- |
| `a` | the app |

### end

```mach
pub fun end()
```

wait for what is being fetched as the editor ends, and let it go

