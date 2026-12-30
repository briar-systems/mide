[mide](../README.md) / [core](README.md) / **app**

# mide.core.app

the editor's state and the operations on it that every part shares

an App is the open documents, the panes they and every other view are shown in, the
prompt and what has the focus. the commands act on it, the shell draws it, and neither is
known here, so this module is the one both may import.

a view is a tab of a pane. its kind is a row of VIEWS, which says where one opens when it
is asked for and is not on screen, and any pane takes any kind.

Source: [`src/core/app.mach`](../../../src/core/app.mach)

Uses types from [`mide.core.config`](config.md), [`mide.core.files`](files.md), [`mide.core.folders`](folders.md), [`mide.core.keymap`](keymap.md), [`mide.core.tasks`](tasks.md), [`mide.lang.build`](../lang/build.md), [`mide.lang.dap`](../lang/dap.md), [`mide.lang.language`](../lang/language.md), [`mide.lang.lsp`](../lang/lsp.md), [`mide.lang.problems`](../lang/problems.md), [`mide.lang.shape`](../lang/shape.md), [`mide.sys.watch`](../sys/watch.md), [`mide.term.terminal`](../term/terminal.md), [`mide.text.doc`](../text/doc.md), [`mide.text.edit`](../text/edit.md), [`mide.ui.body.choice`](../ui/body/choice.md), [`mide.ui.body.chord`](../ui/body/chord.md), [`mide.ui.body.color`](../ui/body/color.md), [`mide.ui.body.entries`](../ui/body/entries.md), [`mide.ui.body.number`](../ui/body/number.md), [`mide.ui.body.table`](../ui/body/table.md), [`mide.ui.body.text`](../ui/body/text.md), [`mide.ui.body.yesno`](../ui/body/yesno.md), [`mide.ui.panes`](../ui/panes.md), [`mide.ui.popup`](../ui/popup.md), [`mide.ui.prompt`](../ui/prompt.md), [`mide.ui.shells`](../ui/shells.md).

| Type | | |
| :--- | :--- | :--- |
| [`Zone`](#zone) | `def` | what holds the keyboard |
| [`Kind`](#kind) | `def` | what a tab shows |
| [`Chooser`](#chooser) | `rec` | an empty pane's chooser |
| [`Info`](#info) | `rec` | one kind of view: a row here and its function in the shell's table are all a new one takes |
| [`Item`](#item) | `rec` | one thing the completion popup offers |
| [`Completion`](#completion) | `rec` | the completion popup |
| [`Break`](#break) | `rec` | a line the debugger is to stop at |
| [`Row`](#row) | `rec` | a row of the debugger's variables: a scope, a variable, or a part of one |
| [`Debug`](#debug) | `rec` | the debugger |
| [`Job`](#job) | `rec` | a task of the chain under way, or a background one kept from the chain before |
| [`Symbol`](#symbol) | `rec` | what a yes to the open question does one symbol of the outline |
| [`Outline`](#outline) | `rec` | the outline view: the symbols of the document being worked on |
| [`Find`](#find) | `rec` | the find bar |
| [`Entry`](#entry) | `rec` | one row of the settings view |
| [`Group`](#group) | `rec` | a category of the settings view, and how many of its rows the search leaves |
| [`TasksView`](#tasksview) | `rec` | the tasks view |
| [`Settings`](#settings) | `rec` | the settings view |
| [`Card`](#card) | `rec` | what a view gives of the detail its list has no room beside it for |
| [`Aside`](#aside) | `rec` | the detail of a narrow view, open in a box over the screen |
| [`Place`](#place) | `def` | what a press of the right button landed on, which says whose menu opens |
| [`Asked`](#asked) | `rec` | what an extension asked a person, whose answer goes to a function it left |
| [`Menu`](#menu) | `rec` | the menu a press of the right button opened |
| [`Filing`](#filing) | `rec` | what a question about a file in the tree is about |
| [`Guest`](#guest) | `rec` | another at work in the editor beside the user: an agent, with a place of its own |
| [`Watched`](#watched) | `rec` | whose file the Agent File view shows |
| [`Where`](#where) | `rec` | where the user is: the pane with the keyboard, and in a document the cursor and its text |
| [`Kept`](#kept) | `rec` | input of one frame that is acted on in another |
| [`App`](#app) | `rec` | everything the editor is |
| [`Keeper`](#keeper) | `rec` | what the module that keeps projects does for the rest, which cannot name it, as it reaches the views |

| Functions | |
| :--- | :--- |
| [`init`](#init) | set up an app with no document and no folder |
| [`doc_of`](#doc_of) | the document a tab shows, with the tab's view made the one acting on it |
| [`shown`](#shown) | the document being worked on: what the pane a document was last used in shows, or nil |
| [`opts`](#opts) | how a document's text is laid out, from the settings and its language |
| [`say`](#say) | show a message in the status bar |
| [`working`](#working) | the folder being worked in: the one the document shown is in, else the last one was shown from |
| [`worked`](#worked) | remember the folder being worked in, for once another view covers the document |
| [`folder_of`](#folder_of) | the folder a path is in, else the one being worked in |
| [`base`](#base) | the folder tools run in for one of the window's: its project, else itself, else, with none opened, the working directory |
| [`based`](#based) | whether a folder is a place to work in, one that was opened or a project, and not just whatever folder a lone file happens to lie in |
| [`settings`](#settings-1) | the settings of what is in one of the window's folders |
| [`settings_of`](#settings_of) | the settings of a file, by the folder it is in, the window's for one in none |
| [`whole`](#whole) | the whole path of a name in the interface, or of what was typed for one, owned by the caller |
| [`adopt`](#adopt) | make the folder opened a project when it is not one, and say whether it is one now |
| [`running`](#running) | whether a program the editor ran is going: the run terminal's, or a task's in its own |
| [`boxed`](#boxed) | whether a popup is open over a view, which has the keys |
| [`busy`](#busy) | whether anything the editor ran is under way: the run terminal's program, or a task of a chain, past background tasks that are ready and run on until they are stopped |
| [`building`](#building) | whether a task runs quietly, as a build that reads its records does |
| [`tasks_all`](#tasks_all) | every task of a folder: the language's own, those extensions offer and the settings', made again when any of them changed |
| [`chose_in`](#chose_in) | the name the user chose in a group, or nil |
| [`info_of`](#info_of) | what a view is: its kind's row, but for a panel, which says its own name, title and side |
| [`info`](#info-1) | what a tab's view is |
| [`widget`](#widget) | the id of the widget that takes a pane's keyboard |
| [`zone_of`](#zone_of) | what holding the keyboard means for a pane |
| [`holds_shown`](#holds_shown) | whether the pane with the keyboard shows a view of a kind |
| [`holds`](#holds) | whether a pane holds a tab of a kind |
| [`focus`](#focus) | move the keyboard to a pane, unfolding it |
| [`reach`](#reach) | move the keyboard to a pane as it stands, folded or not |
| [`owed`](#owed) | whether the last frame kept input for the next, which then takes nothing newer |
| [`resume`](#resume) | give a frame the input the last one kept, in place of what is in it |
| [`holding`](#holding) | a pane's widget holds the keyboard, unless it is already on its way elsewhere |
| [`used`](#used) | note the pane the keyboard is in, and what that makes it for documents |
| [`name`](#name) | a path as the interface names it: under its folder when it is in one, whole otherwise |
| [`tabbed`](#tabbed) | whether some pane has a tab for a document, shown or not |
| [`short`](#short) | what a document with a file is called where there is little room: the last part of its name, and as much before it as tells it from the others in tabs |
| [`asking`](#asking) | note that the editor itself asks the next question, and what its answer goes to |
| [`question`](#question) | ask a yes or no question, a yes doing what an ASK_ value names |
| [`share_clip`](#share_clip) | hand the copied text to the terminal's clipboard too, by OSC 52 |
| [`guest`](#guest-1) | the guest a client is, made when it is not one yet |
| [`guest_of`](#guest_of) | the guest one of a client's agents is, made when it is not one yet |
| [`guest_name`](#guest_name) | append what a guest is called: the name it gave, else its client's, with a number where one before it is called the same |
| [`guest_at`](#guest_at) | put a guest at a place in a document, as one cursor or one selection |
| [`guest_read`](#guest_read) | note that a guest read a file that is not open, for a user who follows it later |
| [`guest_gone`](#guest_gone) | forget the guests of a client that has gone |
| [`guests_rest`](#guests_rest) | forget those of a client's agents that have not moved for long, as nothing says when one is done |
| [`follows`](#follows) | whether the user follows the agents, which is having the Agent File view open |
| [`guests_left`](#guests_left) | note that a document is closing, which takes the guests' views of it with it |
| [`where`](#where-1) | where the user is now |
| [`stayed`](#stayed) | whether the user is where they were |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `EDITOR` | `Zone` | `0` | a document |
| `LIST` | `Zone` | `1` | a list or a tree |
| `FIND` | `Zone` | `2` | the find bar |
| `TERM` | `Zone` | `3` | a terminal whose program is running, which takes nearly every key |
| `IDLE` | `Zone` | `4` | a folded pane, which takes none |
| `DRAWN` | `Zone` | `5` | a canvas, which takes every key no command is bound to |
| `TYPE` | `Zone` | `6` | a field in a view, which takes the keys that type |
| `VIEW` | `Zone` | `7` | a view with nothing to type into, as a terminal whose program ended, which takes none |
| `DOC` | `Kind` | `0` |  |
| `FILES` | `Kind` | `1` |  |
| `OUTLINE` | `Kind` | `2` |  |
| `PROBLEMS` | `Kind` | `3` |  |
| `TERMINAL` | `Kind` | `4` |  |
| `OUTPUT` | `Kind` | `5` |  |
| `DEBUG` | `Kind` | `6` |  |
| `SETTINGS` | `Kind` | `7` |  |
| `EXTENSIONS` | `Kind` | `8` |  |
| `PANEL` | `Kind` | `9` | a list an extension fills, which one its item says |
| `TASKS` | `Kind` | `10` |  |
| `PROJECTS` | `Kind` | `11` |  |
| `SHELL` | `Kind` | `12` |  |
| `AGENT_FILE` | `Kind` | `13` |  |
| `CANVAS` | `Kind` | `14` |  |
| `KINDS` | `usize` | `15` |  |
| `OPENED` | `usize` | `14` | the kinds a user opens and an arrangement names: the rest are an agent's |
| `CHOOSE_CAP` | `usize` | `128` | bytes of an empty pane's search |
| `DOCK_NONE` | `u8` | `0` | the side of the screen a kind opens at |
| `DOCK_LEFT` | `u8` | `1` |  |
| `DOCK_BOTTOM` | `u8` | `2` |  |
| `DOCK_BESIDE` | `u8` | `3` | beside the documents, whose pane it halves |
| `VIEWS` | `[KINDS]Info` | `[KINDS]Info{...}` |  |
| `THEN_NOTHING` | `u8` | `0` | what follows a build that succeeds |
| `THEN_RUN` | `u8` | `1` |  |
| `THEN_DEBUG` | `u8` | `2` |  |
| `THEN_TEST` | `u8` | `3` |  |
| `INFO` | `u8` | `0` | how much a note or a problem matters, as the editor's marks count it |
| `ERROR` | `u8` | `1` |  |
| `WARNING` | `u8` | `2` |  |
| `NOTE` | `u8` | `3` |  |
| `Q_COMMAND` | `usize` | `0` | the questions the prompt is opened on |
| `Q_LINE` | `usize` | `1` |  |
| `Q_SAVE_AS` | `usize` | `2` |  |
| `Q_RENAME` | `usize` | `3` |  |
| `Q_PLACE` | `usize` | `4` |  |
| `Q_VIEW` | `usize` | `5` |  |
| `Q_NEW` | `usize` | `6` |  |
| `Q_NEW_FOLDER` | `usize` | `7` |  |
| `Q_MOVE` | `usize` | `8` |  |
| `Q_OPEN` | `usize` | `9` |  |
| `Q_EXT` | `usize` | `10` | a line of text an extension asked for |
| `Q_EXT_PICK` | `usize` | `11` | one of a list an extension offered |
| `DEBUG_OFF` | `u8` | `0` | where a debugged program is |
| `DEBUG_STARTING` | `u8` | `1` | the adapter is not ready for breakpoints yet |
| `DEBUG_LOADING` | `u8` | `2` | it has them and is loading the program |
| `DEBUG_RUNNING` | `u8` | `3` |  |
| `DEBUG_STOPPED` | `u8` | `4` |  |
| `JOB_WAITING` | `u8` | `0` | where a task of a chain is |
| `JOB_RUNNING` | `u8` | `1` |  |
| `JOB_READY` | `u8` | `2` | a background task, running and ready for what needs it |
| `JOB_DONE` | `u8` | `3` | ended well |
| `JOB_FAILED` | `u8` | `4` | ended badly, or could not start |
| `JOB_SKIPPED` | `u8` | `5` | not started, as what it needs failed or the chain was stopped |
| `ASK_CLOSE` | `u8` | `0` |  |
| `ASK_QUIT` | `u8` | `1` |  |
| `ASK_PANE` | `u8` | `2` |  |
| `ASK_DELETE` | `u8` | `3` |  |
| `ASK_OVERWRITE` | `u8` | `4` |  |
| `ASK_RELOAD` | `u8` | `5` |  |
| `ASK_EXT` | `u8` | `6` | a question an extension asked |
| `FIND_CAP` | `usize` | `256` |  |
| `ROW_FILE` | `u8` | `0` | what a row of the settings view is |
| `ROW_HEAD` | `u8` | `1` | a category's name over its settings |
| `ROW_SET` | `u8` | `2` | a setting |
| `ROW_KEY` | `u8` | `3` | a command and its keys |
| `ALL` | `mide.core.config.Category` | `255` | the group of every row |
| `SET_NONE` | `u8` | `0` | which popup is open over the settings view |
| `SET_TEXT` | `u8` | `1` | a text being typed |
| `SET_NUMBER` | `u8` | `2` | a number being typed or stepped |
| `SET_CHOICE` | `u8` | `3` | one of a setting's choices being picked |
| `SET_LIST` | `u8` | `4` | a list being edited |
| `SET_COLOR` | `u8` | `5` | a color or a style being picked |
| `SET_CHORD` | `u8` | `6` | a chord being pressed for a command |
| `SET_MAP` | `u8` | `7` | a table of text to text being edited |

## Variables

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `keeper` | `Keeper` |  | set as the editor starts |

## Types

### Zone

```mach
pub def Zone: u8
```

what holds the keyboard

### Kind

```mach
pub def Kind: u8
```

what a tab shows

### Chooser

```mach
pub rec Chooser {
    leaf: usize;
    data: [CHOOSE_CAP]u8;
    text: loom.widgets.field.Text;
    row:  usize;
}
```

an empty pane's chooser. one pane types into it at a time, the one with the keyboard

| Field | Type | |
| :--- | :--- | :--- |
| `leaf` | `usize` | the pane its search is for, or panes.NONE |
| `data` | `[CHOOSE_CAP]u8` | the search's bytes |
| `text` | `loom.widgets.field.Text` | the search |
| `row` | `usize` | the row picked |

### Info

```mach
pub rec Info {
    name:   str;
    title:  str;
    widget: str;
    zone:   Zone;
    dock:   u8;
    group:  u8;
    about:  str;
    shows:  str;
}
```

one kind of view: a row here and its function in the shell's table are all a new one takes

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | what a settings file calls it |
| `title` | `str` | what its tab says |
| `widget` | `str` | the id its keyboard goes to, or nil for a kind whose every tab has an item of its own |
| `zone` | `Zone` | what holding the keyboard means for it |
| `dock` | `u8` | where one opens |
| `group` | `u8` | views of one group open as tabs of one pane |
| `about` | `str` | what it is, in a few words, where an empty pane offers it. nil for a kind it does not |
| `shows` | `str` | the command that shows it, or nil |

### Item

```mach
pub rec Item {
    label:  str;
    detail: str;
    text:   str;
}
```

one thing the completion popup offers

| Field | Type | |
| :--- | :--- | :--- |
| `label` | `str` | what is shown and matched, owned |
| `detail` | `str` | shown beside it, owned |
| `text` | `str` | what is inserted, owned |

### Completion

```mach
pub rec Completion {
    open:   bool;
    chosen: bool;
    items:  Vector[Item];
    shown:  Vector[usize];
    row:    usize;
    at:     Pos;
    wait:   i64;
    box:    loom.core.geom.Rect;
}
```

the completion popup

| Field | Type | |
| :--- | :--- | :--- |
| `open` | `bool` | it is shown |
| `chosen` | `bool` | the user asked for it or moved in it, so enter takes the row |
| `items` | `Vector[Item]` | what the server offered |
| `shown` | `Vector[usize]` | the items the word so far matches, the best first |
| `row` | `usize` | the highlighted one of shown |
| `at` | `Pos` | where the word being completed starts |
| `wait` | `i64` | the request whose answer fills it |
| `box` | `loom.core.geom.Rect` | where it was last drawn, for the pointer |

### Break

```mach
pub rec Break {
    path: str;
    line: usize;
}
```

a line the debugger is to stop at

| Field | Type | |
| :--- | :--- | :--- |
| `path` | `str` | the file, owned |
| `line` | `usize` | the line |

### Row

```mach
pub rec Row {
    v:     mide.lang.dap.Var;
    depth: usize;
    open:  bool;
}
```

a row of the debugger's variables: a scope, a variable, or a part of one

| Field | Type | |
| :--- | :--- | :--- |
| `v` | `mide.lang.dap.Var` | the variable |
| `depth` | `usize` | how far inside others it is |
| `open` | `bool` | its parts are listed after it |

### Debug

```mach
pub rec Debug {
    dap:    mide.lang.dap.Session;
    state:  u8;
    thread: i64;
    frames: Vector[mide.lang.dap.Frame];
    frame:  usize;
    vars:   Vector[Row];
    row:    usize;
    breaks: Vector[Break];
    tty:    bool;
    code:   i64;
    aim:    str;
    cwd:    str;
    args:   Vector[str];
    env:    Vector[Pair];
}
```

the debugger

| Field | Type | |
| :--- | :--- | :--- |
| `dap` | `mide.lang.dap.Session` | the adapter |
| `state` | `u8` | where the program is, a DEBUG_ value |
| `thread` | `i64` | the thread that stopped |
| `frames` | `Vector[mide.lang.dap.Frame]` | the stack it stopped with, the innermost first |
| `frame` | `usize` | the one of them the variables are of |
| `vars` | `Vector[Row]` | that frame's variables, as the rows of a tree |
| `row` | `usize` | the highlighted row of the debug view, frames first, then variables |
| `breaks` | `Vector[Break]` | the lines to stop at, kept between sessions |
| `tty` | `bool` | the program has the output terminal to itself, so the adapter's word on what it wrote is not needed |
| `code` | `i64` | what the program exited with, or -1 while it has not |
| `aim` | `str` | the program being debugged, owned, or nil |
| `cwd` | `str` | the folder it runs in, owned |
| `args` | `Vector[str]` | its arguments, each owned |
| `env` | `Vector[Pair]` | names set in its environment |

### Job

```mach
pub rec Job {
    task:   mide.core.tasks.Task;
    state:  u8;
    main:   bool;
    quiet:  bool;
    build:  *mide.lang.build.Build;
    term:   *mide.term.terminal.Terminal;
    own:    bool;
    tap:    *Bytes;
    reader: mide.lang.language.Reader;
    reads:  bool;
    lang:   usize;
    root:   str;
}
```

a task of the chain under way, or a background one kept from the chain before

| Field | Type | |
| :--- | :--- | :--- |
| `task` | `mide.core.tasks.Task` | the task, a copy the job owns |
| `state` | `u8` | a JOB_ value |
| `main` | `bool` | the task the chain was started for |
| `quiet` | `bool` | it runs with no terminal, what it writes read only for problems |
| `build` | `*mide.lang.build.Build` | for a quiet one, the child and what reads it, owned, or nil |
| `term` | `*mide.term.terminal.Terminal` | its terminal: the run terminal for the main task, else its own, or nil for a quiet one |
| `own` | `bool` | term is the job's own |
| `tap` | `*Bytes` | what its terminal wrote and is not yet read as lines |
| `reader` | `mide.lang.language.Reader` | how its lines are read for problems, when reads |
| `reads` | `bool` | its lines are read for problems |
| `lang` | `usize` | the place of the language whose settings fill its holes, or language.NONE |
| `root` | `str` | the project's folder it runs for, owned |

### Symbol

```mach
pub rec Symbol {
    name:   str;
    detail: str;
    depth:  usize;
    at:     Pos;
    from:   Pos;
    to:     Pos;
}
```

what a yes to the open question does
one symbol of the outline

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | what it is called, owned |
| `detail` | `str` | what the server says of it, owned |
| `depth` | `usize` | how many symbols it is inside |
| `at` | `Pos` | where its name is |
| `from` | `Pos` | where all of it starts |
| `to` | `Pos` | where all of it ends |

### Outline

```mach
pub rec Outline {
    rows:    Vector[Symbol];
    path:    str;
    version: i64;
    wait:    i64;
    row:     usize;
    here:    usize;
    seen:    Pos;
    fresh:   bool;
}
```

the outline view: the symbols of the document being worked on

| Field | Type | |
| :--- | :--- | :--- |
| `rows` | `Vector[Symbol]` | the symbols, in the order of the file |
| `path` | `str` | the file they are of, owned, or nil |
| `version` | `i64` | the version of it they were asked of |
| `wait` | `i64` | the request not answered yet, or 0 |
| `row` | `usize` | the row picked |
| `here` | `usize` | the row of the symbol the cursor is in, the count of rows or more for none |
| `seen` | `Pos` | where the cursor was when that was last looked for |
| `fresh` | `bool` | the row was moved to follow the cursor, and wants scrolling to |

### Find

```mach
pub rec Find {
    open:        bool;
    replacing:   bool;
    needle_data: [FIND_CAP]u8;
    with_data:   [FIND_CAP]u8;
    needle:      loom.widgets.field.Text;
    with:        loom.widgets.field.Text;
}
```

the find bar

| Field | Type | |
| :--- | :--- | :--- |
| `open` | `bool` | it is shown |
| `replacing` | `bool` | its replace field is shown too |
| `needle` | `loom.widgets.field.Text` | what is looked for |
| `with` | `loom.widgets.field.Text` | what replaces it |

### Entry

```mach
pub rec Entry {
    what: u8;
    i:    usize;
    name: str;
}
```

one row of the settings view

| Field | Type | |
| :--- | :--- | :--- |
| `what` | `u8` | a ROW_ value |
| `i` | `usize` | the setting's row of the table, or the command's index |
| `name` | `str` | a category's name |

### Group

```mach
pub rec Group {
    cat:   mide.core.config.Category;
    name:  str;
    count: usize;
}
```

a category of the settings view, and how many of its rows the search leaves

| Field | Type | |
| :--- | :--- | :--- |
| `cat` | `mide.core.config.Category` | the category, or ALL for every one |
| `name` | `str` | its name, an extension's id for one of an extension's, borrowed from the table |
| `count` | `usize` | how many of its rows the search leaves |

### TasksView

```mach
pub rec TasksView {
    row:     usize;
    field:   usize;
    picked:  str;
    area:    loom.core.geom.Rect;
    mode:    u8;
    key:     usize;
    keys:    mide.ui.popup.Keys;
    text:    mide.ui.body.text.Text;
    choice:  mide.ui.body.choice.Pick;
    entries: mide.ui.body.entries.Entries;
    table:   mide.ui.body.table.Table;
    drawn:   bool;
    to_keys: bool;
}
```

the tasks view

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `usize` | the row of the list of tasks |
| `field` | `usize` | the row of the list of the picked task's keys |
| `picked` | `str` | the name of the task the list is on, owned, or nil |
| `area` | `loom.core.geom.Rect` | where the view was drawn, which a popup is put over |
| `mode` | `u8` | which popup is open, a SET_ value |
| `key` | `usize` | the key the popup changes, of the view's keys |
| `keys` | `mide.ui.popup.Keys` | every key the open popup takes, for the key bar |
| `text` | `mide.ui.body.text.Text` | the text popup's body |
| `choice` | `mide.ui.body.choice.Pick` | the choice popup's body |
| `entries` | `mide.ui.body.entries.Entries` | the list popup's body |
| `table` | `mide.ui.body.table.Table` | the table popup's body |
| `drawn` | `bool` | the view was drawn this frame |
| `to_keys` | `bool` | the list of keys takes the keyboard on the next frame, as after New |

### Settings

```mach
pub rec Settings {
    row:     usize;
    to:      mide.core.config.Source;
    filter:  Bytes;
    rows:    Vector[Entry];
    groups:  Vector[Group];
    group:   usize;
    area:    loom.core.geom.Rect;
    mode:    u8;
    at:      Entry;
    keys:    mide.ui.popup.Keys;
    was:     loom.core.cell.Style;
    owned:   bool;
    text:    mide.ui.body.text.Text;
    number:  mide.ui.body.number.Number;
    choice:  mide.ui.body.choice.Pick;
    entries: mide.ui.body.entries.Entries;
    table:   mide.ui.body.table.Table;
    pick:    mide.ui.body.color.Pick;
    chord:   mide.ui.body.chord.Chord;
    under:   [config.SOURCES]mide.core.config.Config;
    stamp:   u64;
    drawn:   bool;
}
```

the settings view

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `usize` | the row picked |
| `to` | `mide.core.config.Source` | whose file changes go to |
| `filter` | `Bytes` | what the rows are narrowed to |
| `rows` | `Vector[Entry]` | the rows shown, made again each frame |
| `groups` | `Vector[Group]` | the categories, made again each frame |
| `group` | `usize` | the category shown, of groups |
| `area` | `loom.core.geom.Rect` | where the view was drawn, which a popup is put over |
| `mode` | `u8` | which popup is open, a SET_ value |
| `at` | `Entry` | the row being changed |
| `keys` | `mide.ui.popup.Keys` | every key the open popup takes, for the key bar |
| `was` | `loom.core.cell.Style` | the style a pick started from, put back when it is given up |
| `owned` | `bool` | whether the setting picked in was set before the pick made it its own |
| `text` | `mide.ui.body.text.Text` | the text popup's body |
| `number` | `mide.ui.body.number.Number` | the number popup's body |
| `choice` | `mide.ui.body.choice.Pick` | the choice popup's body |
| `entries` | `mide.ui.body.entries.Entries` | the list popup's body |
| `table` | `mide.ui.body.table.Table` | the table popup's body |
| `pick` | `mide.ui.body.color.Pick` | the color popup's body |
| `chord` | `mide.ui.body.chord.Chord` | the key popup's body |
| `under` | `[config.SOURCES]mide.core.config.Config` | one per config.Source: the settings read with only the files before it |
| `stamp` | `u64` | the reading of the settings under is of, 0 for none |
| `drawn` | `bool` | the view was drawn this frame |

### Card

```mach
pub rec Card {
    title: str;
    keys:  mide.ui.popup.Keys;
    body:  fun(*App, usize, loom.core.geom.Rect);
}
```

what a view gives of the detail its list has no room beside it for

| Field | Type | |
| :--- | :--- | :--- |
| `title` | `str` | what the box is headed |
| `keys` | `mide.ui.popup.Keys` | the keys the detail takes |
| `body` | `fun(*App, usize, loom.core.geom.Rect)` | draws the detail of the view a pane shows in a rect |

### Aside

```mach
pub rec Aside {
    open:   bool;
    leaf:   usize;
    kind:   Kind;
    item:   ptr;
    card:   Card;
    keys:   mide.ui.popup.Keys;
    drawn:  bool;
    within: bool;
}
```

the detail of a narrow view, open in a box over the screen

| Field | Type | |
| :--- | :--- | :--- |
| `open` | `bool` | it is |
| `leaf` | `usize` | the pane of the view it is of |
| `kind` | `Kind` | that view's kind |
| `item` | `ptr` | and its tab's item |
| `card` | `Card` | what the view gave this frame |
| `keys` | `mide.ui.popup.Keys` | every key the box takes, for the key bar |
| `drawn` | `bool` | the view was drawn narrow this frame, so the detail still has no place beside it |
| `within` | `bool` | its body is being drawn now |

### Place

```mach
pub def Place: u8
```

what a press of the right button landed on, which says whose menu opens

### Asked

```mach
pub rec Asked {
    owner: u16;
    hook:  u32;
    title: Bytes;
    ids:   Vector[str];
    then:  fun(*App, str);
    else:  fun(*App);
    draft: *Doc;
    back:  mide.ui.panes.Tab;
}
```

what an extension asked a person, whose answer goes to a function it left

| Field | Type | |
| :--- | :--- | :--- |
| `owner` | `u16` | the extension, or 0 for none |
| `hook` | `u32` | the function the answer goes to |
| `title` | `Bytes` | what the prompt is headed, which the prompt borrows |
| `ids` | `Vector[str]` | what each item of a list is to the extension, in the order of the items' tags |
| `then` | `fun(*App, str)` | what the answer goes to when the editor itself asked, or nil |
| `else` | `fun(*App)` | what a no to a yes or no question the editor asked does, or nil for nothing |
| `draft` | `*Doc` | the document lines asked for are written in, until it is saved or closed, or nil |
| `back` | `mide.ui.panes.Tab` | the tab that had the keyboard as lines were asked for, given it back once they are saved or closed, an item of nil for none |

### Menu

```mach
pub rec Menu {
    open: bool;
    at:   Place;
    x:    i32;
    y:    i32;
    row:  usize;
}
```

the menu a press of the right button opened

| Field | Type | |
| :--- | :--- | :--- |
| `open` | `bool` | it is on screen |
| `at` | `Place` | the place that was pressed, a value the menu module names |
| `x` | `i32` | the column the pointer was at |
| `y` | `i32` | its row |
| `row` | `usize` | the row the selection is on |

### Filing

```mach
pub rec Filing {
    at:    str;
    title: Bytes;
}
```

what a question about a file in the tree is about

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `str` | the path acted on, or the folder a new entry goes in, owned, nil before the first |
| `title` | `Bytes` | the prompt's title, which the prompt borrows while it is open |

### Guest

```mach
pub rec Guest {
    id:   u64;
    who:  usize;
    part: str;
    name: str;
    view: *mide.text.doc.View;
    read: str;
    from: Pos;
    turn: u64;
    at:   i64;
}
```

another at work in the editor beside the user: an agent, with a place of its own. the
agents that share a client's connection are told apart by the names they give

| Field | Type | |
| :--- | :--- | :--- |
| `id` | `u64` | its number, never given twice in a run |
| `who` | `usize` | the client it is |
| `part` | `str` | which of the client's agents it is, owned, or nil for the client itself |
| `name` | `str` | what the client calls itself, owned, or nil |
| `view` | `*mide.text.doc.View` | its cursor in the document it is in, which the document owns, or nil when it is in none |
| `read` | `str` | a file it read since with no document made for it, owned, or nil |
| `from` | `Pos` | where it read that from |
| `turn` | `u64` | when it last moved, as its place among all the moves there were |
| `at` | `i64` | when that was, by the clock |

### Watched

```mach
pub rec Watched {
    shown:  u64;
    picked: u64;
    doc:    u64;
    until:  i64;
}
```

whose file the Agent File view shows

| Field | Type | |
| :--- | :--- | :--- |
| `shown` | `u64` | the agent it went to by itself, by its number |
| `picked` | `u64` | the one the user picked, or 0 to have it go by itself |
| `doc` | `u64` | the document last drawn, by its name |
| `until` | `i64` | the user scrolled it, so it stays where they look until then |

### Where

```mach
pub rec Where {
    pane:    usize;
    doc:     u64;
    version: i64;
    anchor:  Pos;
    head:    Pos;
    more:    usize;
}
```

where the user is: the pane with the keyboard, and in a document the cursor and its text

| Field | Type | |
| :--- | :--- | :--- |
| `pane` | `usize` | the pane's name |
| `doc` | `u64` | the document's name, 0 when the pane shows none |
| `version` | `i64` | the document's version |
| `anchor` | `Pos` | where the primary selection starts |
| `head` | `Pos` | where the primary cursor is |
| `more` | `usize` | how many cursors there are |

### Kept

```mach
pub rec Kept {
    keys:  Vector[loom.core.io.Key];
    paste: Bytes;
}
```

input of one frame that is acted on in another

| Field | Type | |
| :--- | :--- | :--- |
| `keys` | `Vector[loom.core.io.Key]` | the keys, in their order |
| `paste` | `Bytes` | pasted text, which came after them |

### App

```mach
pub rec App {
    u:          *loom.core.ui.Ui;
    s:          *loom.core.session.Session;
    depth:      loom.core.color.Depth;
    cfg:        mide.core.config.Config;
    keys:       mide.core.keymap.Map;
    folders:    mide.core.folders.Folders;
    project:    str;
    docs:       Vector[*Doc];
    spoken:     usize;
    lay:        mide.ui.panes.Layout;
    editor:     usize;
    into:       usize;
    tree:       mide.core.files.Tree;
    picked:     u64;
    followed:   u64;
    choice:     Chooser;
    zone:       Zone;
    refocus:    bool;
    to_find:    bool;
    prompt:     mide.ui.prompt.Prompt;
    find:       Find;
    clip:       Bytes;
    note:       Bytes;
    level:      u8;
    ask:        bool;
    asking:     u8;
    shut_leaf:  usize;
    shut:       mide.ui.panes.Tab;
    pulled:     mide.ui.panes.Tab;
    pulling:    bool;
    pull_x:     i32;
    pull_y:     i32;
    unfolded:   usize;
    question:   Bytes;
    answer:     mide.ui.body.yesno.YesNo;
    ask_keys:   mide.ui.popup.Keys;
    quit:       bool;
    next:       str;
    page:       usize;
    problems:   mide.lang.problems.List;
    problem:    usize;
    jobs:       Vector[Job];
    out:        str;
    outs:       Vector[Pair];
    shaper:     mide.lang.shape.Shaper;
    then:       u8;
    tooled:     usize;
    runner:     mide.term.terminal.Terminal;
    job_shown:  usize;
    chose:      str;
    chose_test: str;
    tasks:      Vector[mide.core.tasks.Task];
    tasks_at:   u64;
    tasks_in:   usize;
    tasks_of:   usize;
    tasks_era:  usize;
    servers:    Vector[*mide.lang.lsp.Server];
    roots_due:  i64;
    comp:       Completion;
    hover:      Bytes;
    hover_on:   bool;
    places:     Vector[mide.lang.lsp.Location];
    trail:      Vector[mide.lang.lsp.Location];
    shaping:    str;
    dbg:        Debug;
    outline:    Outline;
    later:      Kept;
    turn:       Kept;
    wanted:     Vector[usize];
    asked:      Asked;
    status:     Bytes;
    waited:     bool;
    guests:     Vector[Guest];
    shells:     mide.ui.shells.Shells;
    moves:      u64;
    met:        u64;
    watched:    Watched;
    was:        Where;
    acted:      u64;
    set:        Settings;
    tview:      TasksView;
    aside:      Aside;
    filing:     Filing;
    menu:       Menu;
    loaded:     u64;
    set_at:     [config.SOURCES]str;
    set_as:     [config.SOURCES]mide.text.doc.Stamp;
    set_look:   [config.SOURCES]*mide.sys.watch.Look;
    cx:         i32;
    cy:         i32;
}
```

everything the editor is

| Field | Type | |
| :--- | :--- | :--- |
| `u` | `*loom.core.ui.Ui` | the ui |
| `s` | `*loom.core.session.Session` | the terminal session |
| `depth` | `loom.core.color.Depth` | how many colors the terminal shows, which the look mide starts with is fit to |
| `cfg` | `mide.core.config.Config` | the settings |
| `keys` | `mide.core.keymap.Map` | chord to command |
| `folders` | `mide.core.folders.Folders` | the folders the window has open |
| `project` | `str` | the name of the project mide keeps this window as, borrowed from what keeps it, so what is unsaved is kept as it quits, or nil when it is none |
| `docs` | `Vector[*Doc]` | the open documents |
| `spoken` | `usize` | the count of changes to the languages the documents' languages were found at |
| `lay` | `mide.ui.panes.Layout` | the panes, and which holds the keyboard |
| `editor` | `usize` | the pane a document was last used in, where shown looks, or panes.NONE |
| `into` | `usize` | the pane last used that a file opens in, one showing a document or nothing |
| `tree` | `mide.core.files.Tree` | the folder's files |
| `picked` | `u64` | the tree's selected entry |
| `followed` | `u64` | the key of the file the tree's row last followed, or 0 |
| `choice` | `Chooser` | an empty pane's chooser |
| `zone` | `Zone` | what holds the keyboard this frame |
| `refocus` | `bool` | give the keyboard to the focused pane on the next frame |
| `to_find` | `bool` | or to the find bar |
| `prompt` | `mide.ui.prompt.Prompt` | the popup every question is asked in |
| `find` | `Find` | the find bar |
| `clip` | `Bytes` | the text last copied or cut |
| `note` | `Bytes` | the status bar's message |
| `level` | `u8` | how much the note matters |
| `ask` | `bool` | a yes or no question is open |
| `asking` | `u8` | what a yes to it does, an ASK_ value |
| `shut_leaf` | `usize` | the pane the question is about closing |
| `shut` | `mide.ui.panes.Tab` | or the tab |
| `pulled` | `mide.ui.panes.Tab` | the tab the pointer holds, to drop on another pane |
| `pulling` | `bool` | the pointer has left where it took it, so a release drops it |
| `pull_x` | `i32` | where it took it |
| `pull_y` | `i32` | and the row |
| `unfolded` | `usize` | the pane a press opened, until a new run of presses begins, or NONE |
| `question` | `Bytes` | its text |
| `answer` | `mide.ui.body.yesno.YesNo` | its answer under way |
| `ask_keys` | `mide.ui.popup.Keys` | every key its popup takes, for the key bar |
| `quit` | `bool` | the loop should end |
| `next` | `str` | the folder the editor starts again on once it has ended, owned, or nil to be done |
| `page` | `usize` | lines the editor shows, which a page motion moves by |
| `problems` | `mide.lang.problems.List` | what the compiler and the language server found |
| `problem` | `usize` | the problem selected in the panel |
| `jobs` | `Vector[Job]` | the tasks of the chain under way, and background ones kept from chains before |
| `out` | `str` | the program the last good build wrote, absolute, owned, or nil |
| `outs` | `Vector[Pair]` | each output the last good build named by its artifact, to its absolute path |
| `then` | `u8` | what the chain under way is for, a THEN_ value |
| `tooled` | `usize` | the place of the language whose tools the chain under way uses |
| `runner` | `mide.term.terminal.Terminal` | the terminal the project's program and its tests run in |
| `job_shown` | `usize` | the job whose terminal the Output view shows, or tasks.NONE for the run terminal |
| `chose` | `str` | the name of the run task the user chose, owned, or nil for its group's default |
| `chose_test` | `str` | the name of the test task the user chose, the same |
| `tasks` | `Vector[mide.core.tasks.Task]` | every task, made by tasks_all |
| `tasks_at` | `u64` | the tasks.offered they were made at, 0 when the settings changed since |
| `tasks_in` | `usize` | the place of the folder they are of |
| `tasks_of` | `usize` | the place of the language they were made for |
| `tasks_era` | `usize` | the language.epoch they were made at |
| `servers` | `Vector[*mide.lang.lsp.Server]` | language servers, each keeping its place until retired |
| `roots_due` | `i64` | when their project folders are next looked at |
| `comp` | `Completion` | the completion popup |
| `hover` | `Bytes` | what the hover popup says, shown while hover_on |
| `hover_on` | `bool` | the hover popup is shown |
| `places` | `Vector[mide.lang.lsp.Location]` | the places the prompt lists: references, or a file's symbols |
| `trail` | `Vector[mide.lang.lsp.Location]` | where the cursor was before each jump, for going back |
| `shaping` | `str` | the file a format was asked for, owned, or nil |
| `dbg` | `Debug` | the debugger |
| `outline` | `Outline` | the outline view's symbols |
| `later` | `Kept` | input of a frame kept for the one after, so a burst is acted on in its order |
| `turn` | `Kept` | what was kept, while the frame it was kept for runs |
| `wanted` | `Vector[usize]` | commands asked for by name, run with the frame's keys and before them |
| `waited` | `bool` | the last frame's input was kept for this one, as a box had just gone or the keyboard was on its way to another pane |
| `guests` | `Vector[Guest]` | the agents at work in the editor, each with its place |
| `shells` | `mide.ui.shells.Shells` | what the commands they ran wrote, which the Agent Shell view shows |
| `moves` | `u64` | how many moves the guests have made |
| `met` | `u64` | how many guests there have been |
| `watched` | `Watched` | whose file the Agent File view shows |
| `was` | `Where` | where the user was before the frame's keys and pointer were acted on |
| `acted` | `u64` | how many frames the user has moved or changed something in, for what waits on them |
| `set` | `Settings` | the settings view |
| `tview` | `TasksView` | the tasks view |
| `aside` | `Aside` | the detail of a narrow view, open over the screen |
| `filing` | `Filing` | what the tree's file commands are asking about |
| `menu` | `Menu` | the menu a press of the right button opened |
| `loaded` | `u64` | how many times the settings have been read |
| `set_at` | `[config.SOURCES]str` | the settings files they were read from, one per config.Source, owned or nil |
| `set_as` | `[config.SOURCES]mide.text.doc.Stamp` | each as it was on disk when it was read |
| `set_look` | `[config.SOURCES]*mide.sys.watch.Look` | the watch on each, which says when to compare it again, or nil |
| `cx` | `i32` | the column of the screen the cursor was drawn at, -1 when it was not |
| `cy` | `i32` | its row |

### Keeper

```mach
pub rec Keeper {
    adopt:  fun(*App) bool;
    write:  fun(*App) bool;
    rename: fun(*App, str, str, *Bytes) bool;
    forget: fun(*App, str, *Bytes) bool;
}
```

what the module that keeps projects does for the rest, which cannot name it, as it reaches
the views

| Field | Type | |
| :--- | :--- | :--- |
| `adopt` | `fun(*App) bool` | make the folder opened a project under its own name when it is not one yet, so something can be kept for it, and say whether it is one now |
| `write` | `fun(*App) bool` | write what the window is, and say whether the project's state holds it |
| `rename` | `fun(*App, str, str, *Bytes) bool` | give a project another name, saying why it was not |
| `forget` | `fun(*App, str, *Bytes) bool` | delete a project and its state, saying why it was not |

## Functions

### init

```mach
pub fun init(a: *App, u: *loom.core.ui.Ui, s: *loom.core.session.Session)
```

set up an app with no document and no folder

### doc_of

```mach
pub fun doc_of(t: *mide.ui.panes.Tab) *Doc
```

the document a tab shows, with the tab's view made the one acting on it

### shown

```mach
pub fun shown(a: *App) *Doc
```

the document being worked on: what the pane a document was last used in shows, or nil

### opts

```mach
pub fun opts(a: *App, d: *Doc) mide.text.edit.Opts
```

how a document's text is laid out, from the settings and its language

### say

```mach
pub fun say(a: *App, level: u8, text: str, more: str)
```

show a message in the status bar

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `level` | how much it matters |
| `text` | the message |
| `more` | appended to it, or nil |

### working

```mach
pub fun working(a: *App) usize
```

the folder being worked in: the one the document shown is in, else the last one was shown from

### worked

```mach
pub fun worked(a: *App)
```

remember the folder being worked in, for once another view covers the document

### folder_of

```mach
pub fun folder_of(a: *App, path: str) usize
```

the folder a path is in, else the one being worked in

### base

```mach
pub fun base(a: *App, at: usize) str
```

the folder tools run in for one of the window's: its project, else itself, else, with none
opened, the working directory

### based

```mach
pub fun based(a: *App, at: usize) bool
```

whether a folder is a place to work in, one that was opened or a project, and not just
whatever folder a lone file happens to lie in

### settings

```mach
pub fun settings(a: *App, at: usize) *mide.core.config.Config
```

the settings of what is in one of the window's folders

they are the window's, but for what the folder's own file says of its files, its language's
tools and its tasks. how the window looks and which keys it takes are asked of a.cfg.

### settings_of

```mach
pub fun settings_of(a: *App, path: str) *mide.core.config.Config
```

the settings of a file, by the folder it is in, the window's for one in none

### whole

```mach
pub fun whole(a: *App, given: str) str
```

the whole path of a name in the interface, or of what was typed for one, owned by the caller

### adopt

```mach
pub fun adopt(a: *App) bool
```

make the folder opened a project when it is not one, and say whether it is one now

### running

```mach
pub fun running(a: *App) bool
```

whether a program the editor ran is going: the run terminal's, or a task's in its own

### boxed

```mach
pub fun boxed(a: *App) bool
```

whether a popup is open over a view, which has the keys

### busy

```mach
pub fun busy(a: *App) bool
```

whether anything the editor ran is under way: the run terminal's program, or a task of a
chain, past background tasks that are ready and run on until they are stopped

### building

```mach
pub fun building(a: *App) bool
```

whether a task runs quietly, as a build that reads its records does

### tasks_all

```mach
pub fun tasks_all(a: *App, at: usize, lang: usize) *Vector[mide.core.tasks.Task]
```

every task of a folder: the language's own, those extensions offer and the settings', made
again when any of them changed

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `at` | the folder's place |
| `lang` | the place of the language whose tools make tasks, or language.NONE |

### chose_in

```mach
pub fun chose_in(a: *App, group: mide.core.tasks.Group) str
```

the name the user chose in a group, or nil

### info_of

```mach
pub fun info_of(kind: Kind, item: ptr) Info
```

what a view is: its kind's row, but for a panel, which says its own name, title and side

| Parameter | |
| :--- | :--- |
| `kind` | the kind |
| `item` | the tab's item, or nil |

### info

```mach
pub fun info(t: *mide.ui.panes.Tab) Info
```

what a tab's view is

### widget

```mach
pub fun widget(a: *App, leaf: usize) u64
```

the id of the widget that takes a pane's keyboard

### zone_of

```mach
pub fun zone_of(a: *App, leaf: usize) Zone
```

what holding the keyboard means for a pane

### holds_shown

```mach
pub fun holds_shown(a: *App, kind: Kind) bool
```

whether the pane with the keyboard shows a view of a kind

### holds

```mach
pub fun holds(a: *App, leaf: usize, kind: Kind) bool
```

whether a pane holds a tab of a kind

### focus

```mach
pub fun focus(a: *App, leaf: usize)
```

move the keyboard to a pane, unfolding it

### reach

```mach
pub fun reach(a: *App, leaf: usize)
```

move the keyboard to a pane as it stands, folded or not

### owed

```mach
pub fun owed(a: *App) bool
```

whether the last frame kept input for the next, which then takes nothing newer

### resume

```mach
pub fun resume(a: *App, in: *loom.core.io.Input)
```

give a frame the input the last one kept, in place of what is in it

nothing newer goes in with it, or a paste or a click would overtake the keys that came
before it.

| Parameter | |
| :--- | :--- |
| `a` | the app, which owes a frame input |
| `in` | the frame's input, its size left as it is |

### holding

```mach
pub fun holding(a: *App, leaf: usize, z: Zone)
```

a pane's widget holds the keyboard, unless it is already on its way elsewhere

### used

```mach
pub fun used(a: *App, leaf: usize)
```

note the pane the keyboard is in, and what that makes it for documents

### name

```mach
pub fun name(a: *App, p: str) str
```

a path as the interface names it: under its folder when it is in one, whole otherwise

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `p` | the path, or nil |
| **returns** | the name, borrowed from p |

### tabbed

```mach
pub fun tabbed(a: *App, d: *Doc) bool
```

whether some pane has a tab for a document, shown or not

### short

```mach
pub fun short(a: *App, d: *Doc) str
```

what a document with a file is called where there is little room: the last part of its name,
and as much before it as tells it from the others in tabs

### asking

```mach
pub fun asking(a: *App, then: fun(*App, str), no: fun(*App))
```

note that the editor itself asks the next question, and what its answer goes to

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `then` | what the answer goes to: the text typed, or "" for a yes |
| `no` | what a no to a yes or no question does, or nil for nothing |

### question

```mach
pub fun question(a: *App, what: u8, text: str, more: str)
```

ask a yes or no question, a yes doing what an ASK_ value names

### share_clip

```mach
pub fun share_clip(a: *App)
```

hand the copied text to the terminal's clipboard too, by OSC 52

### guest

```mach
pub fun guest(a: *App, who: usize) *Guest
```

the guest a client is, made when it is not one yet

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `who` | the client |
| **returns** | the guest, good until the next one is made or goes |

### guest_of

```mach
pub fun guest_of(a: *App, who: usize, part: str) *Guest
```

the guest one of a client's agents is, made when it is not one yet

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `who` | the client |
| `part` | what the agent calls itself, which is copied, or nil for the client itself |
| **returns** | the guest, good until the next one is made or goes |

### guest_name

```mach
pub fun guest_name(a: *App, g: *Guest, out: *Bytes)
```

append what a guest is called: the name it gave, else its client's, with a number where one
before it is called the same

### guest_at

```mach
pub fun guest_at(a: *App, g: *Guest, d: *Doc, anchor: Pos, head: Pos)
```

put a guest at a place in a document, as one cursor or one selection

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `g` | the guest |
| `d` | the document |
| `anchor` | where its selection starts, the same as head for a cursor alone |
| `head` | where its cursor is |

### guest_read

```mach
pub fun guest_read(a: *App, g: *Guest, path: str, from: Pos)
```

note that a guest read a file that is not open, for a user who follows it later

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `g` | the guest |
| `path` | the file, which is copied |
| `from` | where it read it from |

### guest_gone

```mach
pub fun guest_gone(a: *App, who: usize)
```

forget the guests of a client that has gone

### guests_rest

```mach
pub fun guests_rest(a: *App)
```

forget those of a client's agents that have not moved for long, as nothing says when one is
done. the one whose file the user looks at stays

### follows

```mach
pub fun follows(a: *App) bool
```

whether the user follows the agents, which is having the Agent File view open

### guests_left

```mach
pub fun guests_left(a: *App, d: *Doc)
```

note that a document is closing, which takes the guests' views of it with it

### where

```mach
pub fun where(a: *App) Where
```

where the user is now

### stayed

```mach
pub fun stayed(x: *Where, y: *Where) bool
```

whether the user is where they were

