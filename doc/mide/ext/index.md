[mide](../README.md) / [ext](README.md) / **index**

# mide.ext.index

the indexes extensions are installed from

an index is a git repository of entries, one a file at index/\<account>/\<name>.toml:

    source = "https://github.com/ann/mide-ext-lua"
    tag    = "v0.1.1"
    commit = "baa67d922bf3e8940c96a5d698b6d0eda1067fe0"
    hash   = "sha256:3ee30ecd..."
    mide   = "0.3.0"
    runs   = ["lua", "lua-language-server", "stylua"]

each pins one release of an extension's own repository: the commit its tag named, the
hash of the files an install takes from it, the least mide it runs on and the programs
it may start. the editor fetches the source at that commit and installs it only when all
of that is so, and only on a mide at least as new as the one it names. an index keeps the
latest pin of each extension and nothing more.

an entry's account is the folder it is in and its name its file's, which together are
the id the extension is installed as, and the source must be a repository of the account.

Source: [`src/ext/index.mach`](../../../src/ext/index.mach)

Uses types from [`mide.ext.host`](host.md).

| Type | | |
| :--- | :--- | :--- |
| [`Entry`](#entry) | `rec` | an extension as an index pins it |

| Functions | |
| :--- | :--- |
| [`entry_dnit`](#entry_dnit) | release what an entry owns |
| [`entry_copy`](#entry_copy) | a copy of an entry that owns its own |
| [`strings_dnit`](#strings_dnit) | release a list of owned strings |
| [`is_commit`](#is_commit) | whether a commit is written as one: 40 digits of lowercase hex |
| [`is_hash`](#is_hash) | whether a hash is written as one: sha256: and 64 digits of lowercase hex |
| [`fetched`](#fetched) | whether a source can be fetched, which is over https alone |
| [`account_of`](#account_of) | the account a repository belongs to, from its url as git writes one: https://\<host>/\<account>/\<repository>, ssh://[\<user>@]\<host>/\<account>/\<repository>, or [\<user>@]\<host>:\<account>/\<repository> as ssh is written for short |
| [`parse_entry`](#parse_entry) | read an entry from its text |
| [`read`](#read) | read every entry of an index's files |

---

## Types

### Entry

```mach
pub rec Entry {
    id:       str;
    account:  str;
    name:     str;
    registry: str;
    source:   str;
    tag:      str;
    commit:   str;
    hash:     str;
    mide:     mide.ext.host.Version;
    runs:     Vector[str];
}
```

an extension as an index pins it

| Field | Type | |
| :--- | :--- | :--- |
| `id` | `str` | account/name, as it is installed |
| `account` | `str` | who publishes it |
| `name` | `str` | its manifest's id |
| `registry` | `str` | the index it is in |
| `source` | `str` | its repository, as a url |
| `tag` | `str` | the release the pin is of |
| `commit` | `str` | the commit the tag named, in hex |
| `hash` | `str` | the hash of what an install takes, sha256:\<hex> |
| `mide` | `mide.ext.host.Version` | the least mide it runs on |
| `runs` | `Vector[str]` | the programs it may start |

## Functions

### entry_dnit

```mach
pub fun entry_dnit(e: *Entry)
```

release what an entry owns

### entry_copy

```mach
pub fun entry_copy(e: *Entry) Entry
```

a copy of an entry that owns its own

### strings_dnit

```mach
pub fun strings_dnit(v: *Vector[str])
```

release a list of owned strings

### is_commit

```mach
pub fun is_commit(text: str) bool
```

whether a commit is written as one: 40 digits of lowercase hex

### is_hash

```mach
pub fun is_hash(text: str) bool
```

whether a hash is written as one: sha256: and 64 digits of lowercase hex

### fetched

```mach
pub fun fetched(source: str) bool
```

whether a source can be fetched, which is over https alone

### account_of

```mach
pub fun account_of(source: str, out: *Bytes) bool
```

the account a repository belongs to, from its url as git writes one:
https://\<host>/\<account>/\<repository>, ssh://[\<user>@]\<host>/\<account>/\<repository>, or
[\<user>@]\<host>:\<account>/\<repository> as ssh is written for short

| Parameter | |
| :--- | :--- |
| `source` | the url |
| `out` | receives the account |
| **returns** | whether the url is of one of those shapes |

### parse_entry

```mach
pub fun parse_entry(text: *u8, n: usize, account: str, name: str, registry: str, out: *Entry, why: *Bytes) bool
```

read an entry from its text

| Parameter | |
| :--- | :--- |
| `text` | the file's bytes |
| `n` | how many |
| `account` | the folder it is in |
| `name` | its file's name without .toml |
| `registry` | the index it is in |
| `out` | receives it, owned, when it is one |
| `why` | receives why it is not |
| **returns** | whether it is an entry |

### read

```mach
pub fun read(dir: str, registry: str, out: *Vector[Entry], bad: *Bytes)
```

read every entry of an index's files

| Parameter | |
| :--- | :--- |
| `dir` | the folder the index's files are in |
| `registry` | the index's url |
| `out` | receives each entry, owned |
| `bad` | receives a line for each file that is not an entry: its path and why |

