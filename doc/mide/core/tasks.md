[mide](../README.md) / [core](README.md) / **tasks**

# mide.core.tasks

the tasks: what the editor builds, tests and runs for a project, each named, with the tasks
it needs first

    [[task]]
    name       = "server"
    artifact   = "game-server"
    args       = ["--port", "8080"]
    dir        = ""
    env        = { LOG = "debug" }
    needs      = ["build"]
    background = true
    ready      = "listening"
    group      = "run"
    default    = false

a task starts a program, a path in the project, a command, a command line, each with the
holes a tool's command line has, or an artifact, what the build last wrote of that name, or
nothing, to run only what it needs. needs names the tasks that run first, each once, and
a background task goes on running and is needed once its output holds its ready text, or
once it starts when it has none. problems names the language whose build reader reads its
output for problems. group puts it under a key: build under F7, test under F6, and run
under Ctrl+F5 and F5, and the one of a group marked default is chosen until the user
chooses another.

tasks come from four places, each over the ones before: the language's own, made from its
build, run and test tools, those extensions offer, then each settings file in turn. a task
of a name given again replaces the one before whole, never field by field.

Source: [`src/core/tasks.mach`](../../../src/core/tasks.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Group`](#group) | `def` | the key a task is under |
| [`Key`](#key) | `rec` | one key of a [[task]] |
| [`Tool`](#tool) | `def` | the language's tool a task made from one starts |
| [`Task`](#task) | `rec` | one task |

| Functions | |
| :--- | :--- |
| [`make`](#make) | a task of a name with nothing else said, from a place |
| [`task_dnit`](#task_dnit) | release a task's text |
| [`free`](#free) | release every task of a list, and the list |
| [`copy`](#copy) | a copy of a task, its own text |
| [`find`](#find) | the place of the task of a name, or NONE |
| [`starts_one`](#starts_one) | whether a task names no more than one of what it can start |
| [`starts`](#starts) | whether a task starts anything of its own, and is not only what it needs |
| [`chosen`](#chosen) | the task chosen in a group: the one of the name chosen, else the default from the place that counts most, else the group's first, else none |
| [`plan`](#plan) | the tasks a task needs and the task itself, in an order that runs each after what it needs, each once |
| [`group_of`](#group_of) | the group of a name, or GROUPS when it is none |
| [`read`](#read) | read a settings file's tasks over those of the files before it, a name given again replacing its task whole |
| [`put`](#put) | put a task in a list, in the place of one of its name, which it replaces whole |
| [`of_language`](#of_language) | the tasks a language's tools make: build from its build tool, run from its run tool, else from the program its build writes, and test from its test tool, each its group's default |
| [`offer`](#offer) | take what an extension offers for a folder in place of what it offered for it before |
| [`offered_by`](#offered_by) | what an extension offers for one folder after another |
| [`withdraw`](#withdraw) | take away what an extension offered |
| [`forsake`](#forsake) | take away what was offered for a folder, as it leaves the project |
| [`all`](#all) | every task of a folder: the language's own, then those extensions offer for it, then those the files keep, each over the ones before, among extensions the first to offer a name keeping it |
| [`text`](#text) | append a task as a settings file holds it, a table of its own |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `usize` | `0 - 1` |  |
| `OFFERED` | `u8` | `254` | the from of a task an extension offered, past every config.Source |
| `LANGUAGE` | `u8` | `255` | the from of a task made from a language's tool, beneath every other |
| `NO_GROUP` | `Group` | `0` | under no key, run as another needs it or from the Tasks view |
| `BUILD` | `Group` | `1` | F7 |
| `TEST` | `Group` | `2` | F6 |
| `RUN` | `Group` | `3` | Ctrl+F5, and F5 under the debugger |
| `GROUPS` | `usize` | `4` |  |
| `GROUP_NAMES` | `[GROUPS]str` | `[GROUPS]str{...}` |  |
| `NAME` | `usize` | `0` | the keys of a [[task]], in the order the Tasks view lists them and a file writes them, the four that say what it starts together |
| `PROGRAM` | `usize` | `1` |  |
| `COMMAND` | `usize` | `2` |  |
| `ARTIFACT` | `usize` | `3` |  |
| `TOOL` | `usize` | `4` |  |
| `ARGS` | `usize` | `5` |  |
| `DIR` | `usize` | `6` |  |
| `ENV` | `usize` | `7` |  |
| `NEEDS` | `usize` | `8` |  |
| `BACKGROUND` | `usize` | `9` |  |
| `READY` | `usize` | `10` |  |
| `PROBLEMS` | `usize` | `11` |  |
| `GROUP` | `usize` | `12` |  |
| `DEFAULT` | `usize` | `13` |  |
| `KEYS_N` | `usize` | `14` |  |
| `KEYS` | `[KEYS_N]Key` | `[KEYS_N]Key{...}` |  |
| `NO_TOOL` | `Tool` | `0` |  |
| `TOOL_BUILD` | `Tool` | `1` |  |
| `TOOL_RUN` | `Tool` | `2` |  |
| `TOOL_TEST` | `Tool` | `3` |  |
| `TOOLS` | `usize` | `4` |  |
| `TOOL_NAMES` | `[TOOLS]str` | `[TOOLS]str{...}` |  |

## Variables

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `offered` | `u64` | `1` | counts each change to what is offered, so a list made from it knows it is behind |

## Types

### Group

```mach
pub def Group: u8
```

the key a task is under

### Key

```mach
pub rec Key {
    key:     str;
    example: str;
}
```

one key of a [[task]]

| Field | Type | |
| :--- | :--- | :--- |
| `key` | `str` | its name in the file |
| `example` | `str` | a value as a file writes it, shown commented out in a task begun in one |

### Tool

```mach
pub def Tool: u8
```

the language's tool a task made from one starts

### Task

```mach
pub rec Task {
    name:       str;
    from:       u8;
    by:         str;
    program:    str;
    artifact:   str;
    command:    Vector[str];
    tool:       Tool;
    args:       Vector[str];
    dir:        str;
    env:        Vector[Pair];
    needs:      Vector[str];
    background: bool;
    ready:      str;
    problems:   str;
    group:      Group;
    default:    bool;
}
```

one task

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | what it is called, owned, never empty |
| `from` | `u8` | the config.Source of the file it is from, OFFERED or LANGUAGE |
| `by` | `str` | the id of the extension that offered it or of the language it is made from, owned, or nil for one a file names |
| `program` | `str` | the program it starts, a path in the project, owned, or nil |
| `artifact` | `str` | the artifact whose file the build last wrote it starts, owned, or nil |
| `command` | `Vector[str]` | the command line it starts, each owned, empty for none |
| `tool` | `Tool` | the tool of the project's language it starts, as its run tool |
| `args` | `Vector[str]` | arguments given after the program or the command, each owned |
| `dir` | `str` | the folder it starts in, under the project, owned, or nil for the project's |
| `env` | `Vector[Pair]` | names set in its environment, over the editor's own |
| `needs` | `Vector[str]` | the names of the tasks that run before it, each owned |
| `background` | `bool` | it goes on running, and is needed once it is ready |
| `ready` | `str` | the text its output holds once a background task is ready, owned, or nil for ready as it starts |
| `problems` | `str` | the id of the language whose build reader reads its output, owned, or nil |
| `group` | `Group` | the key it is under |
| `default` | `bool` | chosen in its group until the user chooses another |

## Functions

### make

```mach
pub fun make(name: str, from: u8) Task
```

a task of a name with nothing else said, from a place

| Parameter | |
| :--- | :--- |
| `name` | what it is called, copied |
| `from` | where it is from |

### task_dnit

```mach
pub fun task_dnit(t: *Task)
```

release a task's text

### free

```mach
pub fun free(list: *Vector[Task])
```

release every task of a list, and the list

### copy

```mach
pub fun copy(t: *Task) Task
```

a copy of a task, its own text

### find

```mach
pub fun find(list: *Vector[Task], name: str) usize
```

the place of the task of a name, or NONE

### starts_one

```mach
pub fun starts_one(t: *Task) bool
```

whether a task names no more than one of what it can start

### starts

```mach
pub fun starts(t: *Task) bool
```

whether a task starts anything of its own, and is not only what it needs

### chosen

```mach
pub fun chosen(list: *Vector[Task], group: Group, chosen: str) usize
```

the task chosen in a group: the one of the name chosen, else the default from the place
that counts most, else the group's first, else none

| Parameter | |
| :--- | :--- |
| `list` | the tasks |
| `group` | the group |
| `chosen` | the name the user chose, or nil when they have not |
| **returns** | its place, or NONE |

### plan

```mach
pub fun plan(list: *Vector[Task], at: usize, out: *Vector[usize], why: *Bytes) bool
```

the tasks a task needs and the task itself, in an order that runs each after what it needs,
each once

| Parameter | |
| :--- | :--- |
| `list` | the tasks the names are of |
| `at` | the task's place in list |
| `out` | receives the places in list, the task's own last |
| `why` | receives why there is no order, when a name is no task or names lead back to one |
| **returns** | whether there is an order |

### group_of

```mach
pub fun group_of(name: str) usize
```

the group of a name, or GROUPS when it is none

### read

```mach
pub fun read(list: *Vector[Task], t: *toml.value.Table, from: u8, problems: *Bytes)
```

read a settings file's tasks over those of the files before it, a name given again
replacing its task whole

| Parameter | |
| :--- | :--- |
| `list` | the tasks so far |
| `t` | the file, parsed |
| `from` | its config.Source |
| `problems` | receives what is wrong in them |

### put

```mach
pub fun put(list: *Vector[Task], t: Task)
```

put a task in a list, in the place of one of its name, which it replaces whole

| Parameter | |
| :--- | :--- |
| `list` | the list |
| `t` | the task, which this takes |

### of_language

```mach
pub fun of_language(l: *Language, out: *Vector[Task])
```

the tasks a language's tools make: build from its build tool, run from its run tool, else
from the program its build writes, and test from its test tool, each its group's default

| Parameter | |
| :--- | :--- |
| `l` | the language |
| `out` | receives the tasks, each from LANGUAGE and by the language's id |

### offer

```mach
pub fun offer(owner: u16, folder: str, list: Vector[Task])
```

take what an extension offers for a folder in place of what it offered for it before

| Parameter | |
| :--- | :--- |
| `owner` | the extension |
| `folder` | the folder's whole path, or "" for the first of the project |
| `list` | its tasks, each from OFFERED and by it, which this takes |

### offered_by

```mach
pub fun offered_by(owner: u16, nth: usize) *Vector[Task]
```

what an extension offers for one folder after another

| Parameter | |
| :--- | :--- |
| `owner` | the extension |
| `nth` | which of them, from 0 |
| **returns** | the tasks, or nil past the last |

### withdraw

```mach
pub fun withdraw(owner: u16)
```

take away what an extension offered

### forsake

```mach
pub fun forsake(folder: str)
```

take away what was offered for a folder, as it leaves the project

### all

```mach
pub fun all(l: *Language, folder: str, first: bool, kept: *Vector[Task]) Vector[Task]
```

every task of a folder: the language's own, then those extensions offer for it, then those the
files keep, each over the ones before, among extensions the first to offer a name keeping it

| Parameter | |
| :--- | :--- |
| `l` | the language whose tools make tasks, or nil |
| `folder` | the folder's whole path |
| `first` | it is the first of the project |
| `kept` | what the settings files have |
| **returns** | a copy of each, owned |

### text

```mach
pub fun text(t: *Task, out: *Bytes)
```

append a task as a settings file holds it, a table of its own

| Parameter | |
| :--- | :--- |
| `t` | the task |
| `out` | receives the text |

