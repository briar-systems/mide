[mide](../README.md) / [ext](README.md) / **spawn**

# mide.ext.spawn

what a script does with programs: mide.process

a program an extension starts is one its manifest lists, given its words as they are,
with no shell between. it runs apart from the editor: what it writes is read as it comes,
and the function left for its end is called once it has ended and all it wrote is in.

Source: [`src/ext/spawn.mach`](../../../src/ext/spawn.mach)

| Functions | |
| :--- | :--- |
| [`drop`](#drop) | end every program an extension started, or with 0 everyone's, nothing told of their ends |
| [`poll`](#poll) | read what every program wrote, and leave a call for each that has ended |
| [`owed`](#owed) | whether a program waits to be started that the next frame starts |
| [`bind`](#bind) | supply what mide.process declares |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `SOURCE` | `[_]u8` |  | the declarations a script sees as mide.process |

## Functions

### drop

```mach
pub fun drop(owner: u16)
```

end every program an extension started, or with 0 everyone's, nothing told of their ends

### poll

```mach
pub fun poll()
```

read what every program wrote, and leave a call for each that has ended

### owed

```mach
pub fun owed() bool
```

whether a program waits to be started that the next frame starts. one waiting for another
to end is not, as that end wakes the editor

### bind

```mach
pub fun bind(m: *mevl.vm.Vm)
```

supply what mide.process declares

