[mide](../README.md) / [ext](README.md) / **host**

# mide.ext.host

extensions: what each one is while the editor runs

an extension is a folder with a mevl program in it. the program runs in a vm of its own,
and reaches the editor only through the mide.* modules, whose functions the editor
supplies. everything one adds, a language or a command, carries its owner's number, so
all of it goes when the extension does.

Source: [`src/ext/host.mach`](../../../src/ext/host.mach)

Uses types from [`mide.core.calls`](../core/calls.md), [`mide.core.config`](../core/config.md), [`mide.core.panels`](../core/panels.md), [`mide.sys.watch`](../sys/watch.md), [`mide.text.doc`](../text/doc.md).

| Type | | |
| :--- | :--- | :--- |
| [`Version`](#version) | `rec` | a release of mide, as major.minor.patch |
| [`Api`](#api) | `rec` | a version of the mide.* modules |
| [`Kind`](#kind) | `def` | what a program asks a person |
| [`Item`](#item) | `rec` | one thing to pick among |
| [`Question`](#question) | `rec` | a question a program asks, its texts the program's own until the call returns |
| [`Page`](#page) | `rec` | a text shown in a tab that is no file's |
| [`Run`](#run) | `rec` | a program to start, its texts the caller's |
| [`Editor`](#editor) | `rec` | the editor's side of the mide.* modules: everything a program's call does past what the modules keep themselves |
| [`Landed`](#landed) | `def` | what is done once a load that ran on past the frame it began in has ended: given the extension, and why it did not load, or nil when it did |
| [`Ext`](#ext) | `rec` | an extension |
| [`Place`](#place) | `rec` | a folder an extension is loaded from as it is written, in place of one installed of its id |

| Functions | |
| :--- | :--- |
| [`older`](#older) | whether one release came before another |
| [`runs_on`](#runs_on) | whether this mide runs an extension that names a release as the least it runs on |
| [`newer`](#newer) | say that an extension needs a newer mide than this one, naming both |
| [`api_of`](#api_of) | the api a release gives |
| [`api`](#api-1) | the api this mide gives |
| [`given_from`](#given_from) | the first release that gives an api, which an extension that needs it names |
| [`gate`](#gate) | the api an extension is given: what the release its manifest names gives |
| [`satisfies`](#satisfies) | whether an editor that supplies one version runs a program that needs another |
| [`needs`](#needs) | whether an extension is given a version of the modules, as the release its manifest names gives |
| [`api_read`](#api_read) | read a version written major.minor, as 1.0 |
| [`api_write`](#api_write) | write a version as major.minor |
| [`version_read`](#version_read) | read a release written major.minor.patch, as 0.3.0 |
| [`version_write`](#version_write) | write a release as major.minor.patch |
| [`attach`](#attach) | set the editor programs reach, or nil for none, and so what a person's calls to them wait on |
| [`now`](#now) | the time by the editor's clock in milliseconds, the system's where there is no editor |
| [`identify`](#identify) | set an extension's id from its account and its manifest's id |
| [`at`](#at) | the extension in a folder, made when there is none yet |
| [`busy`](#busy) | whether an extension's program is in the middle of a call or of loading, and so takes no call until that has ended |
| [`of`](#of) | the extension of a number, or nil |
| [`hold`](#hold) | keep a function a program handed over, to be called later |
| [`mine`](#mine) | whether a name begins with an extension's local id and a dot, as everything it adds does |
| [`full`](#full) | the name the editor keeps for a name an extension's program wrote |
| [`find`](#find) | the extension with an id, or nil |
| [`may_run`](#may_run) | whether an extension may start a program, which it may when it lists it |
| [`may_start`](#may_start) | whether an extension may start a program with process.run: one its manifest lists, or what a setting it declared with mine holds now, the first of a list, when what that setting starts as is a program the manifest lists |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `MIDE` | `Version` | `Version{...}` | this mide, as its project says |
| `V1_0` | `Api` | `Api{...}` | the versions the mide.* modules grew in, each what a release gives an extension that names it or a later one |
| `V1_1` | `Api` | `Api{...}` |  |
| `V1_2` | `Api` | `Api{...}` |  |
| `V1_3` | `Api` | `Api{...}` |  |
| `V1_4` | `Api` | `Api{...}` |  |
| `V1_5` | `Api` | `Api{...}` |  |
| `V1_6` | `Api` | `Api{...}` |  |
| `V1_7` | `Api` | `Api{...}` |  |
| `V1_8` | `Api` | `Api{...}` |  |
| `LINE` | `Kind` | `0` | a line of text, handed to the function |
| `PICK` | `Kind` | `1` | one of a list, whose id is handed to the function |
| `YES` | `Kind` | `2` | a yes or a no, the function called on a yes |
| `TEXT` | `Kind` | `3` | text of any number of lines, written in a tab of its own, handed to the function |
| `LOCAL` | `str` | `"local"` | the account of an extension that came from nowhere a person installs from: one run by `mide ext` from a folder, or one being written |

## Variables

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `turns` | `bool` | `false` | whether a program is run a turn at a time, as in an editor a person is at: one that runs for long goes on in the frames after, for as long as it takes |
| `FIRST` | `f64` | `0.03` | the seconds a call runs before the frame goes on to be drawn and the rest of the call is done a turn at a time |
| `FIRST_LOAD` | `f64` | `0.25` | the same for a load, before which there is little of the extension's to draw |
| `TURN` | `f64` | `0.008` | the seconds of each frame after that the calls and loads under way share |
| `LIMIT` | `f64` | `60.0` | the seconds a tool runs a program as it loads or a function it left before it is cut off, as no one is there to stop one that never ends |
| `editor` | `*Editor` | `nil` | the editor programs reach, set as it starts |
| `user` | `bool` | `false` | whether a person asked for what is running now, by a key or a press, so that it may take the keyboard |
| `all` | `Vector[*Ext]` |  | every extension there is, each at an address it keeps |
| `settings` | `*mide.core.config.Config` | `nil` | the editor's settings, set as it starts, which every extension reads its own from |
| `settled` | `bool` | `false` | an extension ended its load after the frame that began it, so what lists them is behind |

## Types

### Version

```mach
pub rec Version {
    major: i64;
    minor: i64;
    patch: i64;
}
```

a release of mide, as major.minor.patch. an extension names the least it runs on, and is
given what that release gives: the mide.* modules at the api it gives, and the mevl it embeds

| Field | Type | |
| :--- | :--- | :--- |
| `major` | `i64` | the release's major |
| `minor` | `i64` | its minor |
| `patch` | `i64` | its patch |

### Api

```mach
pub rec Api {
    major: i64;
    minor: i64;
}
```

a version of the mide.* modules. a minor version adds to its major's and takes nothing
away, so a program written for one runs on any later minor of the same major

| Field | Type | |
| :--- | :--- | :--- |
| `major` | `i64` | what a program written for another major cannot count on |
| `minor` | `i64` | what was added within the major |

### Kind

```mach
pub def Kind: u8
```

what a program asks a person

### Item

```mach
pub rec Item {
    id:     str;
    label:  str;
    detail: str;
}
```

one thing to pick among

| Field | Type | |
| :--- | :--- | :--- |
| `id` | `str` | what it is to the extension |
| `label` | `str` | what it says |
| `detail` | `str` | said after it, dimmer, "" for nothing |

### Question

```mach
pub rec Question {
    kind:  Kind;
    owner: u16;
    hook:  u32;
    title: str;
    start: str;
    items: Vector[Item];
    like:  str;
}
```

a question a program asks, its texts the program's own until the call returns

| Field | Type | |
| :--- | :--- | :--- |
| `kind` | `Kind` | what is asked |
| `owner` | `u16` | the extension that asks |
| `hook` | `u32` | the function the answer goes to |
| `title` | `str` | what the box is headed, or the question |
| `start` | `str` | the text a line or a text starts as, or for PICK the id of the item the list opens on, "" for none |
| `items` | `Vector[Item]` | for PICK, what there is to pick among |
| `like` | `str` | for TEXT, a file's name or ending that says its language, "" for none |

### Page

```mach
pub rec Page {
    name:  str;
    title: str;
    like:  str;
    lang:  str;
    text:  View;
    focus: bool;
}
```

a text shown in a tab that is no file's

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | its full name, beginning with the extension's account and id |
| `title` | `str` | what its tab says |
| `like` | `str` | a file's name or ending that says its language, "" for none |
| `lang` | `str` | the id of the language it is in, which comes before like, "" for none |
| `text` | `View` | what it holds |
| `focus` | `bool` | it takes the keyboard |

### Run

```mach
pub rec Run {
    argv:   *str;
    n:      usize;
    folder: str;
    input:  View;
    env:    *str;
    vars:   usize;
}
```

a program to start, its texts the caller's

| Field | Type | |
| :--- | :--- | :--- |
| `argv` | `*str` | its words, the program first |
| `n` | `usize` | how many there are |
| `folder` | `str` | where it runs as the program said it, "" for the folder the editor is open on |
| `input` | `View` | what it is fed |
| `env` | `*str` | variables set over the editor's own, each name=value |
| `vars` | `usize` | how many there are |

### Editor

```mach
pub rec Editor {
    ctx:     ptr;
    now:     fun(ptr) i64;
    say:     fun(ptr, u8, str, str);
    status:  fun(ptr);
    panel:   fun(ptr, *mide.core.panels.Panel);
    show:    fun(ptr, *mide.core.panels.Panel, bool);
    shown:   fun(ptr, *mide.core.panels.Panel) bool;
    want:    fun(ptr, str) bool;
    folder:  fun(ptr, usize) str;
    working: fun(ptr) str;
    doc:     fun(ptr) *Doc;
    docs:    fun(ptr, usize) *Doc;
    doc_at:  fun(ptr, str) *Doc;
    edited:  fun(ptr, *Doc);
    open:    fun(ptr, str, usize, usize, bool, str);
    page:    fun(ptr, *Page);
    asking:  fun(ptr) bool;
    ask:     fun(ptr, *Question);
    unask:   fun(ptr, u16);
    start:   fun(ptr, *Run) ptr;
    take:    fun(ptr, ptr, *Bytes, *Bytes, usize) bool;
    code:    fun(ptr, ptr) i64;
    end:     fun(ptr, ptr);
    look:    fun(ptr, str) ptr;
    changed: fun(ptr, ptr) bool;
    unlook:  fun(ptr, ptr);
    setting: fun(ptr, *Ext, str, str, *mide.core.config.Kind) *mide.core.config.Slot;
    copy:    fun(ptr, View);
    read:    fun(ptr, str, u64, usize, *Bytes) bool;
    size:    fun(ptr, str, *u64) bool;
    unopen:  fun(ptr, *mide.core.panels.Panel, str);
    state:   fun(ptr, str, *Bytes) bool;
    keep:    fun(ptr, str, View);
    focused: fun(ptr) *mide.core.panels.Panel;
}
```

the editor's side of the mide.* modules: everything a program's call does past what the
modules keep themselves. the modules check what a program hands them and decide what it
means, and only then hand it here, so whatever supplies this sees each call as the
editor would. the editor that runs supplies one, and `mide ext test` one that records
what it is asked and answers from a script. every function takes ctx first

| Field | Type | |
| :--- | :--- | :--- |
| `ctx` | `ptr` | what the one that supplies it keeps |
| `now` | `fun(ptr) i64` | milliseconds on a clock that only runs forward, which timers are due by |
| `say` | `fun(ptr, u8, str, str)` | say something on the status bar: a level of app's, who says it, and what |
| `status` | `fun(ptr)` | what the extensions keep on the status bar changed |
| `panel` | `fun(ptr, *mide.core.panels.Panel)` | a panel's rows, cursor or title changed |
| `show` | `fun(ptr, *mide.core.panels.Panel, bool)` | bring a panel on screen, taking the keyboard when grab is set |
| `shown` | `fun(ptr, *mide.core.panels.Panel) bool` | whether a panel is on screen |
| `want` | `fun(ptr, str) bool` | run a command by its full name, as a key bound to it would, once the function that asked has given back. false when there is no such command |
| `folder` | `fun(ptr, usize) str` | a folder of the project by its place from 0, the first the one it is known by, nil past the last |
| `working` | `fun(ptr) str` | the folder being worked in |
| `doc` | `fun(ptr) *Doc` | the document being worked on, or nil |
| `docs` | `fun(ptr, usize) *Doc` | the open documents, one by its place from 0, nil past the last |
| `doc_at` | `fun(ptr, str) *Doc` | the document open on a path a program said, or nil |
| `edited` | `fun(ptr, *Doc)` | a program changed the text of a document |
| `open` | `fun(ptr, str, usize, usize, bool, str)` | open a file by the path a program said, at a line and a column counted from 1, 0 for none, taking the keyboard when grab is set: in the view of the opener of a full name it is given, or "" for the opener that takes it, else as text |
| `page` | `fun(ptr, *Page)` | show a page |
| `asking` | `fun(ptr) bool` | whether a box is open already, so nothing more may be asked |
| `ask` | `fun(ptr, *Question)` | ask a person something, the answer posted as a call to the question's hook |
| `unask` | `fun(ptr, u16)` | an extension ended, and is owed no answer |
| `start` | `fun(ptr, *Run) ptr` | start a program, nil when it cannot be |
| `take` | `fun(ptr, ptr, *Bytes, *Bytes, usize) bool` | take in what a program wrote since, each stream kept to a most and the rest let go, true once it has ended and all it wrote is in |
| `code` | `fun(ptr, ptr) i64` | the status a program ended with |
| `end` | `fun(ptr, ptr)` | end a program, if it runs, and let go of it |
| `look` | `fun(ptr, str) ptr` | watch a path a program said, a folder when it ends in a separator |
| `changed` | `fun(ptr, ptr) bool` | whether a path watched changed since this was last asked |
| `unlook` | `fun(ptr, ptr)` | watch a path no longer |
| `setting` | `fun(ptr, *Ext, str, str, *mide.core.config.Kind) *mide.core.config.Slot` | what a setting of an extension holds for a path, or with "" for the window, its kind set, or nil when it declared none |
| `copy` | `fun(ptr, View)` | put text on the clipboard |
| `read` | `fun(ptr, str, u64, usize, *Bytes) bool` | read bytes of a file a program said from an offset, as many as there are up to a count, appended. false when it cannot be read |
| `size` | `fun(ptr, str, *u64) bool` | the size of a file a program said, false when it cannot be read |
| `unopen` | `fun(ptr, *mide.core.panels.Panel, str)` | an opener did not set up the view it was handed for a file: the view goes, the file opening as text in its place, and why is said |
| `state` | `fun(ptr, str, *Bytes) bool` | what a view kept, by its full name, appended: false while there is none, as before a project's state is read |
| `keep` | `fun(ptr, str, View)` | keep a text for a view, by its full name, with the project's state |
| `focused` | `fun(ptr) *mide.core.panels.Panel` | the panel whose tab has the keyboard, or nil |

### Landed

```mach
pub def Landed: fun(*Ext, *Bytes)
```

what is done once a load that ran on past the frame it began in has ended: given the
extension, and why it did not load, or nil when it did

### Ext

```mach
pub rec Ext {
    id:        str;
    local:     str;
    account:   str;
    dir:       str;
    name:      str;
    version:   str;
    about:     str;
    mide:      Version;
    runs:      Vector[str];
    owner:     u16;
    vm:        *mevl.vm.Vm;
    peak_wait: i64;
    keeps:     usize;
    job:       *mide.core.calls.Call;
    loading:   Landed;
    since:     i64;
    hooks:     Vector[mevl.vm.Value];
    status:    Bytes;
    said:      Bytes;
    why:       usize;
    ok:        bool;
    cfg:       *mide.core.config.Config;
    seen:      [2]*mide.sys.watch.Look;
    was:       [2]mide.text.doc.Stamp;
    dev:       str;
    aside:     bool;
    gone:      bool;
    strs:      mevl.vm.Type;
    strs_seen: bool;
}
```

an extension

| Field | Type | |
| :--- | :--- | :--- |
| `id` | `str` | what it is called: account/local, as ann/lua |
| `local` | `str` | the id its manifest gives, which the names it adds begin with |
| `account` | `str` | who publishes it, the folder its own folder is in |
| `dir` | `str` | its folder |
| `name` | `str` | what a person calls it |
| `version` | `str` | its own version, as it writes it |
| `about` | `str` | what it does, in a line |
| `mide` | `Version` | the least release of mide it runs on, which gives it the api it is held to |
| `runs` | `Vector[str]` | the programs it may start, each as it is found on the path |
| `owner` | `u16` | its number, from 1, which everything it adds carries |
| `vm` | `*mevl.vm.Vm` | the vm its program runs in, or nil when it holds none |
| `peak_wait` | `i64` | longest time a callback waited in the queue in milliseconds |
| `keeps` | `usize` | how many functions of its program the editor holds to call |
| `job` | `*mide.core.calls.Call` | the call its program is in the middle of, which goes on in the next frame, or nil |
| `loading` | `Landed` | what is done once its program has loaded, while it is in the middle of that and goes on in the next frame, or nil |
| `since` | `i64` | when that call or that load began, by clock |
| `hooks` | `Vector[mevl.vm.Value]` | those functions, each known to the editor by its place here |
| `status` | `Bytes` | what it keeps on the status bar |
| `said` | `Bytes` | what it wrote and why it failed, for a person to read |
| `why` | `usize` | where in that the last failure begins |
| `ok` | `bool` | its program loaded and ran, or is loading |
| `cfg` | `*mide.core.config.Config` | the settings as they now are, which its program reads its own from |
| `seen` | `[2]*mide.sys.watch.Look` | the watches on its manifest and its program, so it is loaded again when one changes |
| `was` | `[2]mide.text.doc.Stamp` | those two files as they were when it was last loaded |
| `dev` | `str` | the path [extensions] dev names it by, which is its folder or the folder its folder is in, owned, or nil for one that is installed |
| `aside` | `bool` | it is installed and set aside, as a dev folder holds its id |
| `gone` | `bool` | it is not loaded and not shown: removed, a dev folder no longer named, or set aside, and only its number is kept |
| `strs` | `mevl.vm.Type` | the program's []str type, NO_TYPE when it names none |
| `strs_seen` | `bool` | strs was looked up in the program the vm holds now |

### Place

```mach
pub rec Place {
    dir:     str;
    account: str;
    from:    str;
}
```

a folder an extension is loaded from as it is written, in place of one installed of its id

| Field | Type | |
| :--- | :--- | :--- |
| `dir` | `str` | the extension's folder |
| `account` | `str` | whose it is |
| `from` | `str` | the path [extensions] dev names, which is dir or the folder dir is in |

## Functions

### older

```mach
pub fun older(a: Version, b: Version) bool
```

whether one release came before another

### runs_on

```mach
pub fun runs_on(need: Version) bool
```

whether this mide runs an extension that names a release as the least it runs on

### newer

```mach
pub fun newer(need: Version, out: *Bytes)
```

say that an extension needs a newer mide than this one, naming both

| Parameter | |
| :--- | :--- |
| `need` | the release it names |
| `out` | receives "it needs mide \<need>, and this is mide \<this>" |

### api_of

```mach
pub fun api_of(v: Version) Api
```

the api a release gives

| Parameter | |
| :--- | :--- |
| `v` | the release |
| **returns** | the api of the last level at or before it. a release older than every level gives the first |

### api

```mach
pub fun api() Api
```

the api this mide gives

### given_from

```mach
pub fun given_from(need: Api, out: *Version) bool
```

the first release that gives an api, which an extension that needs it names

| Parameter | |
| :--- | :--- |
| `need` | the api |
| `out` | receives the release |
| **returns** | whether any release this mide knows of gives it |

### gate

```mach
pub fun gate(x: *Ext) Api
```

the api an extension is given: what the release its manifest names gives

### satisfies

```mach
pub fun satisfies(have: Api, need: Api) bool
```

whether an editor that supplies one version runs a program that needs another

### needs

```mach
pub fun needs(c: *mevl.vm.Call, x: *Ext, since: Api, what: str) bool
```

whether an extension is given a version of the modules, as the release its manifest names
gives. what came in a later version is refused it, so an extension that names a release
behaves as it did on that release, and one that uses more says so

| Parameter | |
| :--- | :--- |
| `c` | the call that uses it, which fails, saying why, when it may not |
| `x` | the extension |
| `since` | the version what it uses came in, as V1_1 |
| `what` | what it uses, said in the failure, as "a view at main" |
| **returns** | whether it may |

### api_read

```mach
pub fun api_read(text: str, out: *Api) bool
```

read a version written major.minor, as 1.0

| Parameter | |
| :--- | :--- |
| `text` | the version |
| `out` | receives it |
| **returns** | whether text is one |

### api_write

```mach
pub fun api_write(v: Api, out: *Bytes)
```

write a version as major.minor

### version_read

```mach
pub fun version_read(text: str, out: *Version) bool
```

read a release written major.minor.patch, as 0.3.0

| Parameter | |
| :--- | :--- |
| `text` | the release |
| `out` | receives it |
| **returns** | whether text is one |

### version_write

```mach
pub fun version_write(v: Version, out: *Bytes)
```

write a release as major.minor.patch

### attach

```mach
pub fun attach(e: *Editor)
```

set the editor programs reach, or nil for none, and so what a person's calls to them
wait on

### now

```mach
pub fun now() i64
```

the time by the editor's clock in milliseconds, the system's where there is no editor

### identify

```mach
pub fun identify(x: *Ext, local: str)
```

set an extension's id from its account and its manifest's id

| Parameter | |
| :--- | :--- |
| `x` | the extension |
| `local` | the id its manifest gives |

### at

```mach
pub fun at(dir: str, account: str) *Ext
```

the extension in a folder, made when there is none yet. one that was gone is in play
again, but for one set aside, which comes back only once no dev folder holds its id

| Parameter | |
| :--- | :--- |
| `dir` | its folder |
| `account` | who publishes it |

### busy

```mach
pub fun busy(owner: u16) bool
```

whether an extension's program is in the middle of a call or of loading, and so takes no
call until that has ended

### of

```mach
pub fun of(owner: u16) *Ext
```

the extension of a number, or nil

### hold

```mach
pub fun hold(x: *Ext, f: mevl.vm.Value) u32
```

keep a function a program handed over, to be called later

| Parameter | |
| :--- | :--- |
| `x` | the extension |
| `f` | the function, or nil |
| **returns** | its place among the extension's hooks, or calls.NONE for nil |

### mine

```mach
pub fun mine(x: *Ext, name: str) bool
```

whether a name begins with an extension's local id and a dot, as everything it adds does

### full

```mach
pub fun full(x: *Ext, name: str, out: *Bytes) str
```

the name the editor keeps for a name an extension's program wrote. its own, which begin
with its local id, have its account before them, as git.show is ann/git.show, so two
accounts' extensions of one name never meet. any other is the editor's or another
extension's, and is kept as written

| Parameter | |
| :--- | :--- |
| `x` | the extension |
| `name` | the name as its program wrote it |
| `out` | receives the name kept, which the result is while out is not changed |

### find

```mach
pub fun find(id: str) *Ext
```

the extension with an id, or nil

### may_run

```mach
pub fun may_run(x: *Ext, program: str) bool
```

whether an extension may start a program, which it may when it lists it

| Parameter | |
| :--- | :--- |
| `x` | the extension |
| `program` | the first word of the command line |

### may_start

```mach
pub fun may_start(x: *Ext, program: str) bool
```

whether an extension may start a program with process.run: one its manifest lists, or what
a setting it declared with mine holds now, the first of a list, when what that setting
starts as is a program the manifest lists. so a program a person names in their own file
in place of the listed one is started, as a tool's command line starts it

