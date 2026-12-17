[mide](../README.md) / [ext](README.md) / **act**

# mide.ext.act

what a script does with commands and menus: mide.command and mide.menu

Source: [`src/ext/act.mach`](../../../src/ext/act.mach)

Uses types from [`mide.core.commands`](../core/commands.md).

| Functions | |
| :--- | :--- |
| [`place_kind`](#place_kind) | what a command's at names as it is found now: one of the extension's views, one of its openers, or a name that is neither yet, which is a page or a view added later, or a name mistyped |
| [`bind_command`](#bind_command) | supply what mide.command declares |
| [`bind_menu`](#bind_menu) | supply what mide.menu declares |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `COMMAND` | `[_]u8` |  | the declarations a script sees as mide.command and as mide.menu |
| `MENU` | `[_]u8` |  |  |

## Functions

### place_kind

```mach
pub fun place_kind(x: *Ext, c: *mide.core.commands.Command) str
```

what a command's at names as it is found now: one of the extension's views, one of its
openers, or a name that is neither yet, which is a page or a view added later, or a name
mistyped. said where an author reads what an extension adds, never as a warning

| Parameter | |
| :--- | :--- |
| `x` | the extension |
| `c` | its command, at a place by name |
| **returns** | "view", "opener", "page or later view", or "later view" where pages are not |

### bind_command

```mach
pub fun bind_command(m: *mevl.vm.Vm)
```

supply what mide.command declares

### bind_menu

```mach
pub fun bind_menu(m: *mevl.vm.Vm)
```

supply what mide.menu declares

