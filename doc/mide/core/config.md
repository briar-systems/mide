[mide](../README.md) / [core](README.md) / **config**

# mide.core.config

settings: one record, filled from defaults, then the user's file, then the project's own,
then the folder's

a setting is a field of Config and one row of the table rows builds, which names the key
it is read from and what it holds. load reads a TOML file over the record, so a file sets
only what it names and each file wins over the ones before it. the [keys] table maps a
key chord to a command by name, and is kept as written for the command table to resolve.

the user's file is mide/config.toml in the host's config folder, as std.process.env.config_dir
finds it. a project's own is private to the user, beside its state in the state folder, as
the projects module names it. a folder's is .mide.toml at its root, and goes with the folder.

Source: [`src/core/config.mach`](../../../src/core/config.mach)

Uses types from [`mide.core.tasks`](tasks.md).

| Type | | |
| :--- | :--- | :--- |
| [`Bind`](#bind) | `rec` | a key chord bound to a command, as a file wrote it |
| [`Config`](#config) | `rec` | every setting |
| [`Slot`](#slot) | `rec` | what a setting an extension declared holds, of which the one its kind names is used |
| [`Extra`](#extra) | `rec` | a setting an extension declared, in the table of the file named by the extension's id |
| [`Kind`](#kind) | `def` | what a setting holds |
| [`Offer`](#offer) | `def` | the values an entry of a map setting may be picked from, when they are not typed |
| [`Choice`](#choice) | `rec` | one of the values a choice setting takes |
| [`Check`](#check) | `def` | whether an entry of a list setting may stand where it is, saying why when it may not |
| [`Category`](#category) | `def` | a category of the settings, as a person looks for one |
| [`Row`](#row) | `rec` | one setting: where a file names it, what it holds and where it lives |
| [`Source`](#source) | `def` | whose file settings are read from |
| [`Part`](#part) | `rec` | a part of the interface with a look of its own |
| [`Rows`](#rows) | `def` |  |

| Functions | |
| :--- | :--- |
| [`choices_free`](#choices_free) | release a list of choices and what each holds |
| [`declare`](#declare) | declare a setting for an extension, in the place of one of that name that was taken away, as its own was when it is loaded again or another extension of its id is loaded in its place |
| [`undeclare`](#undeclare) | take away every setting an extension declared |
| [`declared`](#declared) | a setting an extension declared, or nil when there is none of that name |
| [`extra`](#extra-1) | what a setting an extension declared holds now, or nil when there is none of that name |
| [`own_section`](#own_section) | whether a table of the settings file is the editor's own, so no extension may be named so |
| [`derive`](#derive) | give every part no file set the look the theme gives it, and the theme the parts that are colors of its own |
| [`rows`](#rows-1) | the table of settings over one record |
| [`defaults`](#defaults) | the settings every run starts from |
| [`free`](#free) | release everything the record owns |
| [`color_of`](#color_of) | read a color from n bytes: a name, "default", "#rrggbb" or a palette index |
| [`style_of`](#style_of) | read a style: a color, attributes and "on" before a background, as "bold red on black" |
| [`color_name`](#color_name) | append a color as a file names it |
| [`style_name`](#style_name) | append a style as a file names it |
| [`quote`](#quote) | append text as a TOML string, quoted |
| [`show_list`](#show_list) | append a list as a file holds it |
| [`show_map`](#show_map) | append a map as a file holds it, on one line, each key quoted |
| [`show`](#show) | append a setting's value as a file holds it |
| [`template`](#template) | append a settings file that names every setting at its default, commented out |
| [`apply`](#apply) | read TOML text over the settings |
| [`choice_at`](#choice_at) | where a value is among a choice setting's choices |
| [`offered`](#offered) | what a map setting's values may be picked from, each owned and released by choices_free, left empty for a value typed |
| [`pair_ok`](#pair_ok) | whether a pair may stand at a place in a map setting |
| [`entry_ok`](#entry_ok) | whether an entry may stand at a place in a list setting |
| [`fits`](#fits) | whether a setting takes a value |
| [`load`](#load) | read a settings file over the settings, a missing file changing nothing |
| [`env_text`](#env_text) | append an environment variable's value |
| [`extensions_path`](#extensions_path) | the folder the user's extensions are in, owned by the caller, or nil when no home is known |
| [`api_path`](#api_path) | the folder the script modules are declared in for tools that read scripts, owned, or nil |
| [`cache_path`](#cache_path) | the folder kept for this machine alone, mide in the host's cache folder, owned, or nil when std finds none: what can be fetched again, and what a person agreed to here, which must not travel with the settings |
| [`home_text`](#home_text) | the user's home folder, appended, or false when std finds none |
| [`state_path`](#state_path) | mide in the host's state folder, owned, or nil when none is known: what this machine keeps of the work done on it, its own paths and unsaved text, which never travels with the settings |
| [`old_state_path`](#old_state_path) | where 0.10 and before kept what is in the state folder, owned, or nil when it is the same folder or none is known |
| [`user_path`](#user_path) | the user's settings file, owned by the caller, or nil when no home is known |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `REGISTRY` | `str` | `"https://github.com/briar-systems/mide-ext"` | the index every editor starts with, the one the extensions of mide's own are in |
| `INT` | `Kind` | `0` |  |
| `BOOL` | `Kind` | `1` |  |
| `TEXT` | `Kind` | `2` | an owned str |
| `LIST` | `Kind` | `3` | a Vector[str] of owned strs |
| `COLOR` | `Kind` | `4` |  |
| `STYLE` | `Kind` | `5` |  |
| `CHOICE` | `Kind` | `6` | an owned str, one of the row's choices |
| `MAP` | `Kind` | `7` | a Vector[Pair] of owned strs, each key once, a file's keys over another's |
| `C_EDITOR` | `Category` | `0` |  |
| `C_INTERFACE` | `Category` | `1` |  |
| `C_THEME` | `Category` | `2` |  |
| `C_SYNTAX` | `Category` | `3` |  |
| `C_FILES` | `Category` | `4` |  |
| `C_TOOLS` | `Category` | `5` |  |
| `C_EXTENSIONS` | `Category` | `6` |  |
| `C_MCP` | `Category` | `7` |  |
| `C_KEYS` | `Category` | `8` |  |
| `C_OWN` | `Category` | `9` | an extension's own, named by its id |
| `CATEGORIES` | `usize` | `9` | those named here, before the extensions' |
| `CATEGORY_NAMES` | `[CATEGORIES]str` | `[CATEGORIES]str{...}` |  |
| `YOURS` | `Source` | `0` | the user's own, in every folder |
| `PROJECT` | `Source` | `1` | the user's own for one project, kept in the state folder |
| `FOLDER` | `Source` | `2` | the open folder's, which came with the folder |
| `SOURCES` | `usize` | `3` | how many there are, each read over the one before |
| `P_LIST` | `usize` | `0` |  |
| `P_LIST_TEXT` | `usize` | `1` |  |
| `P_LIST_IDLE` | `usize` | `2` |  |
| `P_HEADER` | `usize` | `3` |  |
| `P_TAB` | `usize` | `4` |  |
| `P_TAB_ACTIVE` | `usize` | `5` |  |
| `P_TAB_SHOWN` | `usize` | `6` |  |
| `P_RULE` | `usize` | `7` |  |
| `P_RULE_HELD` | `usize` | `8` |  |
| `P_DROP` | `usize` | `9` |  |
| `P_TITLE` | `usize` | `10` |  |
| `P_OPEN_FILE` | `usize` | `11` |  |
| `P_POPUP` | `usize` | `12` |  |
| `P_STATUS` | `usize` | `13` |  |
| `P_STATUS_BUSY` | `usize` | `14` |  |
| `P_STATUS_PAUSED` | `usize` | `15` |  |
| `P_STATUS_ERROR` | `usize` | `16` |  |
| `P_STATUS_WARN` | `usize` | `17` |  |
| `P_KEY` | `usize` | `18` |  |
| `P_KEY_LABEL` | `usize` | `19` |  |
| `P_MARK_ERROR` | `usize` | `20` |  |
| `P_MARK_WARN` | `usize` | `21` |  |
| `P_MARK_NOTE` | `usize` | `22` |  |
| `P_AGENT` | `usize` | `23` |  |
| `P_HERE` | `usize` | `24` |  |
| `P_ADDED` | `usize` | `25` |  |
| `P_CHANGED` | `usize` | `26` |  |
| `P_REMOVED` | `usize` | `27` |  |
| `P_BAR_TRACK` | `usize` | `28` |  |
| `P_BAR_THUMB` | `usize` | `29` |  |
| `P_BAR_MATCH` | `usize` | `30` |  |
| `P_LANE` | `usize` | `31` | the first of the eight lanes of a graph an extension draws |
| `P_REF` | `usize` | `39` | the badges an extension's rows show |
| `P_HEAD` | `usize` | `40` |  |
| `P_TAG` | `usize` | `41` |  |
| `P_REMOTE` | `usize` | `42` |  |
| `PARTS` | `usize` | `43` |  |

## Variables

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `extras` | `Vector[Extra]` |  | every setting an extension declared |
| `stale` | `bool` | `false` | a setting was declared or taken away since the settings were last read |

## Types

### Bind

```mach
pub rec Bind {
    chord:   str;
    command: str;
}
```

a key chord bound to a command, as a file wrote it

| Field | Type | |
| :--- | :--- | :--- |
| `chord` | `str` | the keys, as "ctrl+shift+p" |
| `command` | `str` | the command's name, empty to unbind the chord |

### Config

```mach
pub rec Config {
    tab:             i64;
    spaces:          bool;
    numbers:         bool;
    wrap:            bool;
    format_on_save:  bool;
    trim_on_save:    bool;
    final_newline:   bool;
    auto_complete:   bool;
    scroll_margin:   i64;
    mouse:           bool;
    mark_open:       bool;
    scrollbar:       bool;
    key_bar:         bool;
    outline_follow:  bool;
    tree_follow:     bool;
    previews:        bool;
    tree_width:      i64;
    panel_height:    i64;
    views_open:      bool;
    layout:          str;
    skip:            str;
    open_with:       Vector[Pair];
    lsp:             bool;
    semantic:        bool;
    shell:           str;
    registries:      Vector[str];
    check_updates:   bool;
    dev:             Vector[str];
    debugger:        Vector[str];
    tasks:           Vector[mide.core.tasks.Task];
    syntax:          [syntax.CLASSES]loom.core.cell.Style;
    theme:           loom.core.theme.Theme;
    part:            [PARTS]loom.core.cell.Style;
    own:             [PARTS]bool;
    mcp:             bool;
    selection:       loom.core.color.Color;
    agent_selection: loom.core.color.Color;
    info:            loom.core.color.Color;
    gutter:          loom.core.cell.Style;
    gutter_now:      loom.core.cell.Style;
    binds:           Vector[Bind];
    extra:           Vector[Slot];
}
```

every setting

| Field | Type | |
| :--- | :--- | :--- |
| `tab` | `i64` | cells a tab shows as, and the width of one indent |
| `spaces` | `bool` | indent with spaces rather than tabs |
| `numbers` | `bool` | show line numbers |
| `wrap` | `bool` | cut a line too long for its view into rows |
| `format_on_save` | `bool` | format a file as it is saved, where its language has a formatter |
| `trim_on_save` | `bool` | drop trailing blanks from every line as a file is saved |
| `final_newline` | `bool` | end a file with a newline as it is saved |
| `auto_complete` | `bool` | offer completions as a word is typed, not only when asked |
| `scroll_margin` | `i64` | lines kept between the cursor and the view's edge |
| `mouse` | `bool` | take the mouse |
| `mark_open` | `bool` | draw the file being worked on in the accent in the file tree |
| `scrollbar` | `bool` | a scroll bar at the right edge of a document taller than its view |
| `key_bar` | `bool` | a row under the status bar naming the keys that matter where the keyboard is |
| `outline_follow` | `bool` | the outline follows the cursor, the symbol it is in marked and kept in view |
| `tree_follow` | `bool` | the file tree's row follows the file being worked on |
| `previews` | `bool` | a file that is only looked at gives its tab to the next one |
| `tree_width` | `i64` | columns the views docked at the left open with |
| `panel_height` | `i64` | rows the views docked along the bottom open with |
| `views_open` | `bool` | a view opens by itself when something happens in it |
| `layout` | `str` | the panes a folder opens with, as the layout module writes them, owned |
| `skip` | `str` | folder names the file finder never enters, separated by spaces |
| `open_with` | `Vector[Pair]` | what a file opens in by its name: a pattern to an opener's full name or text |
| `lsp` | `bool` | run the language servers the languages name |
| `semantic` | `bool` | color names by what a language server says they are |
| `shell` | `str` | the terminal's shell, empty for $SHELL, or %COMSPEC% on Windows |
| `registries` | `Vector[str]` | the indexes extensions are installed from, each a git repository |
| `check_updates` | `bool` | the indexes are read by themselves, and the status bar counts the updates there are |
| `dev` | `Vector[str]` | the folders extensions are loaded from as they are written, each a path or account=path |
| `debugger` | `Vector[str]` | the debug adapter's command line, {tty} in it standing for the terminal the program is put on |
| `tasks` | `Vector[mide.core.tasks.Task]` | the [[task]] tables, each file's over those before |
| `syntax` | `[syntax.CLASSES]loom.core.cell.Style` | the style of each syntax class |
| `theme` | `loom.core.theme.Theme` | the colors of the interface |
| `part` | `[PARTS]loom.core.cell.Style` | the look of each part of the interface, as the theme gives it or a file set it |
| `own` | `[PARTS]bool` | which parts a file set, the rest following the theme |
| `mcp` | `bool` | agents may connect to this editor and drive it |
| `selection` | `loom.core.color.Color` | the background of selected text |
| `agent_selection` | `loom.core.color.Color` | the background of text an agent has selected |
| `gutter` | `loom.core.cell.Style` | line numbers |
| `gutter_now` | `loom.core.cell.Style` | the cursor's line number |
| `binds` | `Vector[Bind]` | the [keys] tables read so far, later ones winning |
| `extra` | `Vector[Slot]` | what the settings extensions declared hold, one for each of them in order |

### Slot

```mach
pub rec Slot {
    n: i64;
    b: bool;
    s: str;
    l: Vector[str];
}
```

what a setting an extension declared holds, of which the one its kind names is used

### Extra

```mach
pub rec Extra {
    section: str;
    key:     str;
    kind:    Kind;
    about:   str;
    start:   Slot;
    choices: Vector[Choice];
    lo:      i64;
    hi:      i64;
    mine:    bool;
    owner:   u16;
    off:     bool;
}
```

a setting an extension declared, in the table of the file named by the extension's id

| Field | Type | |
| :--- | :--- | :--- |
| `section` | `str` | the extension's id, owned |
| `key` | `str` | its name in that table, owned |
| `kind` | `Kind` | what it holds: INT, BOOL, TEXT, CHOICE or LIST |
| `about` | `str` | what it does, in a line, owned |
| `start` | `Slot` | what it holds until a file sets it |
| `choices` | `Vector[Choice]` | for a CHOICE, the values it takes, each owned |
| `lo` | `i64` | the least a number may be |
| `hi` | `i64` | the most it may be |
| `mine` | `bool` | only the user's own file sets it |
| `owner` | `u16` | the extension |
| `off` | `bool` | its owner took it away. its place is kept, for its owner to give it back |

### Kind

```mach
pub def Kind: u8
```

what a setting holds

### Offer

```mach
pub def Offer: fun(*Vector[Choice])
```

the values an entry of a map setting may be picked from, when they are not typed

| Field | Type | |
| :--- | :--- | :--- |
| `out` |  | receives each, owned |

### Choice

```mach
pub rec Choice {
    name:  str;
    about: str;
}
```

one of the values a choice setting takes

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | the value, as the file holds it |
| `about` | `str` | what it does, in a line |

### Check

```mach
pub def Check: fun(*Vector[str], usize, str, *Bytes) bool
```

whether an entry of a list setting may stand where it is, saying why when it may not

| Field | Type | |
| :--- | :--- | :--- |
| `list` |  | the list it is in |
| `at` |  | its place there, or the length for one being added |
| `entry` |  | the entry |
| `why` |  | receives why it is refused |
| `ret` |  | whether it is taken |

### Category

```mach
pub def Category: u8
```

a category of the settings, as a person looks for one

a category is the row's own and not its table's, so one table can be parted between
categories and several joined in one. an extension's settings are a category of their own,
named by its id.

### Row

```mach
pub rec Row {
    section: str;
    key:     str;
    kind:    Kind;
    at:      ptr;
    about:   str;
    lo:      i64;
    hi:      i64;
    late:    bool;
    own:     *bool;
    mine:    bool;
    cat:     Category;
    choices: *Choice;
    count:   usize;
    check:   Check;
    offer:   Offer;
}
```

one setting: where a file names it, what it holds and where it lives

the file, the loader and the settings view all walk these rows, so a new setting is a
field of Config and one row.

| Field | Type | |
| :--- | :--- | :--- |
| `section` | `str` | the table of the file it is in |
| `key` | `str` | its name in that table |
| `kind` | `Kind` | what it holds |
| `at` | `ptr` | the field |
| `about` | `str` | what it does, in a line, or nil |
| `lo` | `i64` | the least a number may be |
| `hi` | `i64` | the most it may be |
| `late` | `bool` | it is read as mide starts, so a change shows at the next start |
| `own` | `*bool` | for a setting that follows another until it is set, whether it was set, else nil |
| `mine` | `bool` | only the user's own file sets it, since a folder is not to decide it for them |
| `cat` | `Category` | the category it is listed in |
| `choices` | `*Choice` | for a CHOICE, the values it takes |
| `count` | `usize` | how many there are |
| `check` | `Check` | for a LIST, what an entry must be, or nil for any text |
| `offer` | `Offer` | for a MAP, what a value is picked from, or nil for a value typed |

### Source

```mach
pub def Source: u8
```

whose file settings are read from

### Part

```mach
pub rec Part {
    key:   str;
    kind:  Kind;
    fg:    Role;
    bg:    Role;
    attrs: u8;
    about: str;
    hue:   loom.core.color.Color;
}
```

a part of the interface with a look of its own

a part follows the theme until a file sets it: its text and background are two of the
theme's colors, so a theme changed is a part changed. once set it is its own. a new part
is a row here and the place that draws with it.

| Field | Type | |
| :--- | :--- | :--- |
| `key` | `str` | its name in the file's [interface] table |
| `kind` | `Kind` | COLOR for one that is a single color, STYLE for text on a background |
| `fg` | `Role` | the theme color it takes for its text, or for the one color it is |
| `bg` | `Role` | the one it takes for its background |
| `attrs` | `u8` | how the text is drawn |
| `about` | `str` | what it is, in a line |
| `hue` | `loom.core.color.Color` | for a part that is one color no theme color is, the color it takes in place of fg's, or none |

### Rows

```mach
pub def Rows: Vector[Row]
```

## Functions

### choices_free

```mach
pub fun choices_free(v: *Vector[Choice])
```

release a list of choices and what each holds

### declare

```mach
pub fun declare(e: Extra) usize
```

declare a setting for an extension, in the place of one of that name that was taken away,
as its own was when it is loaded again or another extension of its id is loaded in its place

| Parameter | |
| :--- | :--- |
| `e` | the setting, everything it holds copied |
| **returns** | its place, or all ones when another extension has declared it |

### undeclare

```mach
pub fun undeclare(owner: u16)
```

take away every setting an extension declared

### declared

```mach
pub fun declared(section: str, key: str) *Extra
```

a setting an extension declared, or nil when there is none of that name

### extra

```mach
pub fun extra(c: *Config, section: str, key: str, kind: *Kind) *Slot
```

what a setting an extension declared holds now, or nil when there is none of that name

| Parameter | |
| :--- | :--- |
| `c` | the settings |
| `section` | the extension's id |
| `key` | the setting's name |
| `kind` | receives what it holds |

### own_section

```mach
pub fun own_section(name: str) bool
```

whether a table of the settings file is the editor's own, so no extension may be named so

### derive

```mach
pub fun derive(c: *Config)
```

give every part no file set the look the theme gives it, and the theme the parts that are
colors of its own. run after anything changes the theme or a part

| Parameter | |
| :--- | :--- |
| `c` | the settings |

### rows

```mach
pub fun rows(c: *Config, out: *Rows) usize
```

the table of settings over one record

| Parameter | |
| :--- | :--- |
| `c` | the record |
| `out` | receives a row for each setting, in the order the file lists them, and is dropped by the caller. a row points into the record, and is good until the record changes |
| **returns** | how many there are |

### defaults

```mach
pub fun defaults(c: *Config, depth: loom.core.color.Depth)
```

the settings every run starts from

### free

```mach
pub fun free(c: *Config)
```

release everything the record owns

### color_of

```mach
pub fun color_of(s: *u8, n: usize, out: *loom.core.color.Color) bool
```

read a color from n bytes: a name, "default", "#rrggbb" or a palette index

| Parameter | |
| :--- | :--- |
| `s` | the text |
| `n` | its length |
| `out` | receives the color |
| **returns** | whether it is one |

### style_of

```mach
pub fun style_of(s: str, out: *loom.core.cell.Style) bool
```

read a style: a color, attributes and "on" before a background, as "bold red on black"

| Parameter | |
| :--- | :--- |
| `s` | the text |
| `out` | receives the style |
| **returns** | whether every word of it was understood |

### color_name

```mach
pub fun color_name(c: loom.core.color.Color, out: *Bytes)
```

append a color as a file names it

### style_name

```mach
pub fun style_name(st: *loom.core.cell.Style, out: *Bytes)
```

append a style as a file names it

### quote

```mach
pub fun quote(s: str, out: *Bytes)
```

append text as a TOML string, quoted

| Parameter | |
| :--- | :--- |
| `s` | the text |
| `out` | receives it |

### show_list

```mach
pub fun show_list(list: *Vector[str], out: *Bytes)
```

append a list as a file holds it

| Parameter | |
| :--- | :--- |
| `list` | the entries |
| `out` | receives the value |

### show_map

```mach
pub fun show_map(m: *Vector[Pair], out: *Bytes)
```

append a map as a file holds it, on one line, each key quoted

| Parameter | |
| :--- | :--- |
| `m` | the pairs |
| `out` | receives the value |

### show

```mach
pub fun show(r: *Row, out: *Bytes)
```

append a setting's value as a file holds it

| Parameter | |
| :--- | :--- |
| `r` | the setting |
| `out` | receives the value |

### template

```mach
pub fun template(out: *Bytes)
```

append a settings file that names every setting at its default, commented out

it is written from the same table the settings are read by, so it never falls behind.

| Parameter | |
| :--- | :--- |
| `out` | receives the text |

### apply

```mach
pub fun apply(c: *Config, src: *u8, n: usize, from: Source, problems: *Bytes) bool
```

read TOML text over the settings

| Parameter | |
| :--- | :--- |
| `c` | the settings |
| `src` | the text |
| `n` | its length |
| `from` | whose file the text is |
| `problems` | receives what was wrong with it, left alone when nothing was |
| **returns** | whether it is TOML at all |

### choice_at

```mach
pub fun choice_at(r: *Row, name: str) usize
```

where a value is among a choice setting's choices

| Parameter | |
| :--- | :--- |
| `r` | the setting |
| `name` | the value |
| **returns** | its place, or the count of them when it is none of them |

### offered

```mach
pub fun offered(r: *Row, out: *Vector[Choice])
```

what a map setting's values may be picked from, each owned and released by choices_free,
left empty for a value typed

### pair_ok

```mach
pub fun pair_ok(r: *Row, m: *Vector[Pair], at: usize, key: str, value: str, why: *Bytes) bool
```

whether a pair may stand at a place in a map setting

| Parameter | |
| :--- | :--- |
| `r` | the setting, a MAP |
| `m` | the map as it is being made |
| `at` | the pair's place, or the map's length for one being added |
| `key` | its key |
| `value` | its value |
| `why` | receives why not |
| **returns** | whether it may |

### entry_ok

```mach
pub fun entry_ok(r: *Row, list: *Vector[str], at: usize, entry: str, why: *Bytes) bool
```

whether an entry may stand at a place in a list setting

| Parameter | |
| :--- | :--- |
| `r` | the setting, a LIST |
| `list` | the list as it is being made |
| `at` | the entry's place, or the list's length for one being added |
| `entry` | the entry |
| `why` | receives why not |
| **returns** | whether it may |

### fits

```mach
pub fun fits(r: *Row, value: str, problems: *Bytes) bool
```

whether a setting takes a value

| Parameter | |
| :--- | :--- |
| `r` | the setting |
| `value` | the value as a file would hold it |
| `problems` | receives what the setting wants when it does not take it |
| **returns** | whether it does |

### load

```mach
pub fun load(c: *Config, path: str, from: Source, problems: *Bytes)
```

read a settings file over the settings, a missing file changing nothing

| Parameter | |
| :--- | :--- |
| `c` | the settings |
| `path` | the file |
| `from` | whose file it is |
| `problems` | receives what was wrong with it |

### env_text

```mach
pub fun env_text(name: str, out: *Bytes) bool
```

append an environment variable's value

| Parameter | |
| :--- | :--- |
| `name` | the variable |
| `out` | receives its value |
| **returns** | whether it is set to something |

### extensions_path

```mach
pub fun extensions_path() str
```

the folder the user's extensions are in, owned by the caller, or nil when no home is known

### api_path

```mach
pub fun api_path() str
```

the folder the script modules are declared in for tools that read scripts, owned, or nil

### cache_path

```mach
pub fun cache_path() str
```

the folder kept for this machine alone, mide in the host's cache folder, owned, or nil when
std finds none: what can be fetched again, and what a person agreed to here, which must not
travel with the settings

### home_text

```mach
pub fun home_text(out: *Bytes) bool
```

the user's home folder, appended, or false when std finds none

### state_path

```mach
pub fun state_path() str
```

mide in the host's state folder, owned, or nil when none is known: what this machine keeps
of the work done on it, its own paths and unsaved text, which never travels with the settings

### old_state_path

```mach
pub fun old_state_path() str
```

where 0.10 and before kept what is in the state folder, owned, or nil when it is the same
folder or none is known

### user_path

```mach
pub fun user_path() str
```

the user's settings file, owned by the caller, or nil when no home is known

