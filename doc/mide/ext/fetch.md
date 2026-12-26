[mide](../README.md) / [ext](README.md) / **fetch**

# mide.ext.fetch

fetching from git repositories, off the editor's thread

an index and an extension's source are both git repositories, read with mach-git over
https, verified against the host's own trust anchors, with no git on the PATH. a fetch
takes as long as the network does, so each runs on a thread of its own: the editor
starts a job, goes on, and looks each frame for whether it is over.

a job owns everything it reads and writes until it is over, and the editor reads its
results only then. the heap the editor allocates from is safe to share between threads.

Source: [`src/ext/fetch.mach`](../../../src/ext/fetch.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Kind`](#kind) | `def` | what a job is for |
| [`Job`](#job) | `rec` | a fetch, given its work by the editor and its results by its thread |

| Functions | |
| :--- | :--- |
| [`start`](#start) | start a job on a thread of its own |
| [`over`](#over) | whether a job is over, its thread joined once it is |
| [`wait`](#wait) | wait for a job to be over |
| [`job_dnit`](#job_dnit) | release a job that is over |
| [`take`](#take) | take away what an install does not take from a source, and hash the rest |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `INDEX` | `Kind` | `0` | bring a copy of an index's default branch up to date in dir |
| `SOURCE` | `Kind` | `1` | write a source's tree at a commit into dir, keep only what an install takes, and hash it |
| `SWAP` | `str` | `".swap"` | and the lock a copy is put in its place under, and read under |

## Types

### Kind

```mach
pub def Kind: u8
```

what a job is for

### Job

```mach
pub rec Job {
    kind:   Kind;
    url:    str;
    commit: str;
    dir:    str;
    done:   i64;
    ok:     bool;
    why:    Bytes;
    at:     Bytes;
    hash:   Bytes;
    fresh:  bool;
    thread: std.sync.thread.Thread;
}
```

a fetch, given its work by the editor and its results by its thread

| Field | Type | |
| :--- | :--- | :--- |
| `kind` | `Kind` | what it is for |
| `url` | `str` | the repository |
| `commit` | `str` | for SOURCE, the commit to write, or nil for the default branch's |
| `dir` | `str` | where its files go: for INDEX a folder kept between fetches, for SOURCE one that must not be there yet |
| `done` | `i64` | 1 once the thread is over, read and written atomically |
| `ok` | `bool` | it did what it was for |
| `why` | `Bytes` | when not, why |
| `at` | `Bytes` | the commit it fetched, in hex |
| `hash` | `Bytes` | for SOURCE, the hash of what an install takes, sha256:\<hex> |
| `fresh` | `bool` | for INDEX, the copy changed |
| `thread` | `std.sync.thread.Thread` | its thread |

## Functions

### start

```mach
pub fun start(kind: Kind, url: str, commit: str, dir: str) *Job
```

start a job on a thread of its own

| Parameter | |
| :--- | :--- |
| `kind` | what it is for |
| `url` | the repository, copied |
| `commit` | for SOURCE, the commit in hex, copied, or nil for the default branch's |
| `dir` | where its files go, copied |
| **returns** | the job, owned by the caller and released with job_dnit once over says so, or nil when no thread could be started |

### over

```mach
pub fun over(j: *Job) bool
```

whether a job is over, its thread joined once it is

### wait

```mach
pub fun wait(j: *Job)
```

wait for a job to be over

### job_dnit

```mach
pub fun job_dnit(j: *Job)
```

release a job that is over

### take

```mach
pub fun take(dir: str, hash: *Bytes, why: *Bytes) bool
```

take away what an install does not take from a source, and hash the rest

the hash is sha256 over a line for each file, in byte order of its path, as sha256sum
writes it: the file's sha256 in hex, two spaces, its path and a line break. the index
writes it so, from the same files of the same commit, so the two agree on what the
editor installs.

| Parameter | |
| :--- | :--- |
| `dir` | the source, as written |
| `hash` | receives sha256:\<hex> |
| `why` | receives why it is refused |
| **returns** | whether it is one an install takes |

