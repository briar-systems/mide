[mide](../README.md) / [core](README.md) / **openers**

# mide.core.openers

openers: extensions that open files in views of their own, in place of a text document

an opener takes the files whose names fit its patterns, and binary files when it says so:
those holding a NUL in their first 8 KiB. when a person opens a file one takes, the editor
makes a view for it where documents open, named for the opener and a number, and hands
the opener the file's path and the view's name. its open function sets the view up.

a person's [files] open_with comes first: its longest pattern that fits the file's name
names the opener, or text. an opener it names that is not here is passed over for the
usual choice, and said once. then, when several take a file, one whose pattern fits it
comes before one that takes it for being binary, a longer pattern before a shorter, and of
two alike the one added first.
an open function that fails, or gives back without setting its view up, loses the file
to a text document, and why is said. a file a view is open on already goes to that view.

Source: [`src/core/openers.mach`](../../../src/core/openers.mach)

Uses types from [`mide.core.calls`](calls.md), [`mide.core.panels`](panels.md).

| Type | | |
| :--- | :--- | :--- |
| [`Opener`](#opener) | `rec` | an opener |

| Functions | |
| :--- | :--- |
| [`add`](#add) | add an opener, or put one of its name its owner added before back as it is now |
| [`drop`](#drop) | take away every opener an owner added |
| [`fits`](#fits) | whether a name fits a pattern: * any run of characters, ? any one, the rest as it is |
| [`ruled`](#ruled) | what open_with names for a file: the value of its longest pattern that fits the name, of two alike the first |
| [`ruled_at`](#ruled_at) | the opener open_with names for a file, when it is here |
| [`choose`](#choose) | the opener that takes a file, or NONE for a text document |
| [`able`](#able) | the openers that can open a file, whatever it would be chosen for: those whose patterns fit its name, the longest first, then those that take binary files |
| [`view_of`](#view_of) | the view a file is open in already, or nil |
| [`named`](#named) | the place of the opener of a full name, or NONE |
| [`own`](#own) | the name a view is known by to its program: its full name without the account before it |
| [`take`](#take) | the view a file a person opens is shown in, when an opener takes it: the one it is open in already, or one made for it, whose opener is called to set it up |
| [`take_with`](#take_with) | the view of one opener a file is shown in, whatever it would be chosen for: the one of that opener it is open in already, or one made for it |
| [`closed`](#closed) | a view's tab was closed: its extension is told, and a view of a file goes |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `usize` | `0 - 1` | no opener |
| `TEXT` | `str` | `"text"` | what open_with names for a text document |

## Variables

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `all` | `Vector[Opener]` |  | every opener there is, in the order they were added |

## Types

### Opener

```mach
pub rec Opener {
    name:     str;
    ext:      str;
    owner:    u16;
    binary:   bool;
    patterns: Vector[str];
    hook:     u32;
    back:     mide.core.calls.Back;
    made:     u64;
}
```

an opener

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | its full name, which its views' names begin with and commands for them are at, owned |
| `ext` | `str` | the name of its extension, as a person knows it, owned |
| `owner` | `u16` | the extension |
| `binary` | `bool` | it takes binary files |
| `patterns` | `Vector[str]` | the names of files it takes, * for any run of characters and ? for one, owned |
| `hook` | `u32` | its open function |
| `back` | `mide.core.calls.Back` | what is done once open gives back, given the call with the view's serial as ctx |
| `made` | `u64` | how many views it has made, which numbers the next |

## Functions

### add

```mach
pub fun add(o: Opener) bool
```

add an opener, or put one of its name its owner added before back as it is now

| Parameter | |
| :--- | :--- |
| `o` | the opener, which the list owns from here |
| **returns** | whether it was added: false when another owner has one of that name |

### drop

```mach
pub fun drop(owner: u16)
```

take away every opener an owner added

### fits

```mach
pub fun fits(pattern: *u8, name: *u8) bool
```

whether a name fits a pattern: * any run of characters, ? any one, the rest as it is

### ruled

```mach
pub fun ruled(name: str, rules: *Vector[Pair]) str
```

what open_with names for a file: the value of its longest pattern that fits the name, of
two alike the first

| Parameter | |
| :--- | :--- |
| `name` | the file's name, without its folder |
| `rules` | the patterns and what each names, or nil for none |
| **returns** | an opener's full name or TEXT, borrowed from the rules, or nil when none fits |

### ruled_at

```mach
pub fun ruled_at(path: str, rules: *Vector[Pair], missing: *str) usize
```

the opener open_with names for a file, when it is here

| Parameter | |
| :--- | :--- |
| `path` | the file |
| `rules` | a person's open_with, or nil |
| `missing` | as choose has it |
| **returns** | its place, or NONE when no pattern fits, the one that does names text, or the opener it names is not here |

### choose

```mach
pub fun choose(path: str, sniff: fun(str) bool, rules: *Vector[Pair], missing: *str) usize
```

the opener that takes a file, or NONE for a text document

| Parameter | |
| :--- | :--- |
| `path` | the file |
| `sniff` | whether a file is binary, asked only when some opener takes binary files |
| `rules` | a person's open_with, or nil |
| `missing` | receives the opener open_with named that is not here the first time it is passed over, else nil. may be nil |

### able

```mach
pub fun able(path: str, out: *Vector[usize])
```

the openers that can open a file, whatever it would be chosen for: those whose patterns
fit its name, the longest first, then those that take binary files

| Parameter | |
| :--- | :--- |
| `path` | the file |
| `out` | receives the place of each |

### view_of

```mach
pub fun view_of(path: str, by: str) *mide.core.panels.Panel
```

the view a file is open in already, or nil

| Parameter | |
| :--- | :--- |
| `path` | the file's whole path |
| `by` | the opener whose view it is, or nil for any |

### named

```mach
pub fun named(name: str) usize
```

the place of the opener of a full name, or NONE

### own

```mach
pub fun own(name: str) str
```

the name a view is known by to its program: its full name without the account before it

### take

```mach
pub fun take(path: str, sniff: fun(str) bool, rules: *Vector[Pair], missing: *str, asked: bool) *mide.core.panels.Panel
```

the view a file a person opens is shown in, when an opener takes it: the one it is open
in already, or one made for it, whose opener is called to set it up

| Parameter | |
| :--- | :--- |
| `path` | the file's whole path |
| `sniff` | whether a file is binary |
| `rules` | a person's open_with, or nil |
| `missing` | as choose has it |
| `asked` | a person asked for it, so the view may take the keyboard |
| **returns** | the view, to be shown where documents open, or nil when the file is a text document's |

### take_with

```mach
pub fun take_with(at: usize, path: str, asked: bool) *mide.core.panels.Panel
```

the view of one opener a file is shown in, whatever it would be chosen for: the one of that
opener it is open in already, or one made for it

| Parameter | |
| :--- | :--- |
| `at` | the opener's place |
| `path` | the file's whole path |
| `asked` | a person asked for it |
| **returns** | the view |

### closed

```mach
pub fun closed(p: *mide.core.panels.Panel)
```

a view's tab was closed: its extension is told, and a view of a file goes

