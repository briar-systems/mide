[mide](../README.md) / [mcp](README.md) / **tools**

# mide.mcp.tools

the tools an agent has: the table the editor answers from and the bridge lists

a tool is a row: its name, what it is for, its arguments and what runs it. the bridge an
agent's client starts reads this same table to say what there is, so a tool added here is
one an agent has.

Source: [`src/mcp/tools.mach`](../../../src/mcp/tools.mach)

| Functions | |
| :--- | :--- |
| [`schema`](#schema) | a tool's arguments as a json schema, with what every tool also takes |
| [`brief`](#brief) | say the arguments of the tools most used, so that a client which reads a schema only when it needs it can call them without one |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `COUNT` | `usize` | `25` |  |
| `TOOLS` | `[COUNT]Tool` | `[COUNT]Tool{...}` |  |

## Functions

### schema

```mach
pub fun schema(t: *Tool, extra: str, out: *Bytes)
```

a tool's arguments as a json schema, with what every tool also takes

| Parameter | |
| :--- | :--- |
| `t` | the tool |
| `extra` | more properties, as props are written, or nil |
| `out` | receives the schema |

### brief

```mach
pub fun brief(out: *Bytes)
```

say the arguments of the tools most used, so that a client which reads a schema only when
it needs it can call them without one

| Parameter | |
| :--- | :--- |
| `out` | receives them, those a call needs marked with a star and the words one takes after it |

