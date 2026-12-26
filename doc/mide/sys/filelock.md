[mide](../README.md) / [sys](README.md) / **filelock**

# mide.sys.filelock

filelock: a lock on a file that every window of the editor honors, for what they share on disk

the system lets go of one when its holder ends, however it ends. a host or a file system
that keeps no locks gives none, and what one was for goes on without it.

Source: [`src/sys/filelock.mach`](../../../src/sys/filelock.mach)

| Functions | |
| :--- | :--- |
| [`take`](#take) | take a lock, waiting while another holder has it |
| [`leave`](#leave) | let go of a lock |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `usize` | `os.INVALID_HANDLE` | no lock |

## Functions

### take

```mach
pub fun take(path: str, ending: str, shared: bool) usize
```

take a lock, waiting while another holder has it

| Parameter | |
| :--- | :--- |
| `path` | what it is for |
| `ending` | what the lock's own file is named by after that. it is made when it is not there, in a folder that is, and left |
| `shared` | others may have it as shared too |
| **returns** | the lock, or NONE |

### leave

```mach
pub fun leave(h: usize)
```

let go of a lock. NONE is no lock

