[mide](../README.md) / [mcp](README.md) / **agent**

# mide.mcp.agent

the hub agents' asks come to: the door, the asks in the order they came, and their answers

asks are taken one at a time, in the order they came, whoever sent them. what an ask's
tool leaves in it says what is done with it: input is fed to the editor a chord a frame,
as a hand would send it, and it is answered once the frames that caused have run and the
screen is still. so an agent never waits a guessed while, and never reads a screen half
way to another. an ask with a test of its own is set aside until the test says it is
done, and holds nothing up while it waits.

a client need not be an agent. one whose first line names a canvas is a program that
draws: every line it sends after is a message for that canvas, done as it comes and
behind no ask, and what the canvas answers and what the user does in it are sent back.

the settings open the door and shut it, and nothing else does.

Source: [`src/mcp/agent.mach`](../../../src/mcp/agent.mach)

| Functions | |
| :--- | :--- |
| [`on`](#on) | whether mcp is on, and agents can connect |
| [`count`](#count) | how many agents are at work: every client but the programs that draw, and in place of one that is in no file itself, those of its agents that gave a name |
| [`before`](#before) | before a frame: take what clients sent, begin the first ask, and feed the editor the next of the input it has waiting |
| [`after`](#after) | after a frame: answer what is done |
| [`end`](#end) | shut the door as the editor ends |

---

## Functions

### on

```mach
pub fun on() bool
```

whether mcp is on, and agents can connect

### count

```mach
pub fun count(a: *App) usize
```

how many agents are at work: every client but the programs that draw, and in place of one
that is in no file itself, those of its agents that gave a name

### before

```mach
pub fun before(a: *App)
```

before a frame: take what clients sent, begin the first ask, and feed the editor the next
of the input it has waiting. a chord goes alone, and a run of typed characters together

| Parameter | |
| :--- | :--- |
| `a` | the app |

### after

```mach
pub fun after(a: *App, out: loom.core.io.Output) i64
```

after a frame: answer what is done

an ask whose client has gone is dropped unanswered.

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `out` | what the frame left |
| **returns** | how long the loop may sleep at most before it runs again, in milliseconds, or -1 for as long as it likes |

### end

```mach
pub fun end(a: *App)
```

shut the door as the editor ends

