[mide](../README.md) / [text](README.md) / **syntax**

# mide.text.syntax

syntax coloring: a class for each byte of a line

how a language is colored is data: the words it colors, the regions between two marks
that are its comments and strings, the marks that start a name of another kind, and a few
rules about the shape of a word. one scanner reads every language from that data.

a region may run past the end of its line, as a block comment does, so a line is scanned
from the state the line before left: which region is open, and how deep. a document keeps
that state for the start of each line, and an edit forgets it from its line on.

Source: [`src/text/syntax.mach`](../../../src/text/syntax.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Class`](#class) | `def` | what a byte is part of |
| [`State`](#state) | `def` | the state a line leaves the next: which region is open in the low byte, counted from 1, and how deep it is nested or how long its marks are in the high byte |
| [`Region`](#region) | `rec` | text between two marks: a comment or a string |
| [`Span`](#span) | `def` | how far a mark's class runs |
| [`Mark`](#mark) | `rec` | a mark that starts something of another kind: a decorator, a directive, a heading |
| [`Follow`](#follow) | `rec` | what a word is when a mark follows it, as a rust macro is a word before !( |
| [`Lead`](#lead) | `rec` | what a word is when a mark comes before it, as a name is after def and a field after a dot |
| [`Syntax`](#syntax) | `rec` | how one language is colored |

| Functions | |
| :--- | :--- |
| [`class_named`](#class_named) | the class with a name, or CLASSES for no such name |
| [`init`](#init) | a syntax that colors nothing, to add to |
| [`free`](#free) | release everything a syntax holds |
| [`word`](#word) | add a word of a class, kept in order |
| [`words`](#words) | add every word of a space-separated list |
| [`region`](#region-1) | add a region, its marks copied |
| [`mark`](#mark-1) | add a mark, its lead copied |
| [`follow`](#follow-1) | add what a word is when a mark follows it, the mark copied |
| [`lead`](#lead-1) | add what a word is when a mark comes before it, the mark copied |
| [`extra`](#extra) | the bytes beside letters, digits and _ that are part of a word, copied |
| [`scan`](#scan) | give every byte of one line its class |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `PLAIN` | `Class` | `0` |  |
| `KEYWORD` | `Class` | `1` |  |
| `TYPE` | `Class` | `2` |  |
| `FUNCTION` | `Class` | `3` |  |
| `CONSTANT` | `Class` | `4` |  |
| `NUMBER` | `Class` | `5` |  |
| `STRING` | `Class` | `6` |  |
| `COMMENT` | `Class` | `7` |  |
| `ATTRIBUTE` | `Class` | `8` |  |
| `COMPTIME` | `Class` | `9` |  |
| `PUNCT` | `Class` | `10` |  |
| `CLASSES` | `usize` | `11` |  |
| `CLASS_NAMES` | `[CLASSES]str` | `[CLASSES]str{...}` | the name each class is configured under, in class order |
| `WORD` | `Span` | `0` | over the mark and the word that follows it, and only when one does |
| `LINE` | `Span` | `1` | to the end of the line |
| `LONE` | `Span` | `2` | over the mark alone, whatever follows it |

## Types

### Class

```mach
pub def Class: u8
```

what a byte is part of

### State

```mach
pub def State: u16
```

the state a line leaves the next: which region is open in the low byte, counted from 1,
and how deep it is nested or how long its marks are in the high byte. 0 is none open

### Region

```mach
pub rec Region {
    open:   str;
    close:  str;
    class:  Class;
    escape: u8;
    lines:  bool;
    nest:   bool;
    level:  u8;
    most:   u8;
    apart:  bool;
    first:  bool;
    flush:  bool;
    twice:  bool;
}
```

text between two marks: a comment or a string

| Field | Type | |
| :--- | :--- | :--- |
| `open` | `str` | the mark it starts at |
| `close` | `str` | the mark it ends at, or empty to end with its line |
| `class` | `Class` | what its bytes are |
| `escape` | `u8` | the byte that takes the one after it as it stands, 0 for none |
| `lines` | `bool` | it runs on past the end of a line until its close |
| `nest` | `bool` | its open inside it opens another, which its close ends first |
| `level` | `u8` | a byte that stands any number of times where open and close have a %, the close taking as many as the open had, as lua's [==[ and rust's r##" do. 0 for none |
| `most` | `u8` | the most characters there may be between its marks, 0 for any number. text that starts as one and has no close that near is not one, as rust's 'a is no character |
| `apart` | `bool` | it opens only at the start of a line or after a blank, as a shell's # does |
| `first` | `bool` | it opens only as the first thing on its line |
| `flush` | `bool` | it opens only where its line starts, with not so much as a blank before it |
| `twice` | `bool` | its close written twice is not its close, as '' is a ' inside sql's quotes |

### Span

```mach
pub def Span: u8
```

how far a mark's class runs

### Mark

```mach
pub rec Mark {
    lead:   str;
    class:  Class;
    span:   Span;
    first:  bool;
    flush:  bool;
    apart:  bool;
    blanks: bool;
    named:  bool;
}
```

a mark that starts something of another kind: a decorator, a directive, a heading

| Field | Type | |
| :--- | :--- | :--- |
| `lead` | `str` | the mark |
| `class` | `Class` | what it and what it leads are |
| `span` | `Span` | how far that runs |
| `first` | `bool` | only as the first thing on its line |
| `flush` | `bool` | only where its line starts, with not so much as a blank before it |
| `apart` | `bool` | only at the start of a line or after a blank |
| `blanks` | `bool` | blanks may stand between the mark and the word it leads, as in c's #  define |
| `named` | `bool` | the word it leads starts as a name does, not with a digit |

### Follow

```mach
pub rec Follow {
    mark:   str;
    class:  Class;
    blanks: bool;
    first:  bool;
    over:   bool;
}
```

what a word is when a mark follows it, as a rust macro is a word before !(

| Field | Type | |
| :--- | :--- | :--- |
| `mark` | `str` | the mark. a blank at its end stands for the end of the line too |
| `class` | `Class` | what the word is |
| `blanks` | `bool` | blanks may stand between the word and the mark |
| `first` | `bool` | only for a word that is the first thing on its line, as a key is |
| `over` | `bool` | it holds for a word the language lists too, as on: is a key and no constant |

### Lead

```mach
pub rec Lead {
    mark:   str;
    class:  Class;
    blanks: bool;
    shapes: bool;
    under:  bool;
}
```

what a word is when a mark comes before it, as a name is after def and a field after a dot

it is tried before the words the language lists, so a field named as a keyword is is a
field. one of class PLAIN says only that the word is no listed word and no type by its
shape. it is still a function before a ( where the language has calls.

| Field | Type | |
| :--- | :--- | :--- |
| `mark` | `str` | the mark, which a word of it does not end in the middle of. one that is no word is not the end of itself written twice, as the dot of a range is not a field's |
| `class` | `Class` | what the word is |
| `blanks` | `bool` | blanks may stand between the mark and the word |
| `shapes` | `bool` | a PLAIN one still lets the word be a constant or a type by its shape |
| `under` | `bool` | a word the language lists stays what the list says |

### Syntax

```mach
pub rec Syntax {
    words:    Vector[Word];
    regions:  Vector[Region];
    marks:    Vector[Mark];
    follows:  Vector[Follow];
    leads:    Vector[Lead];
    numbers:  bool;
    fold:     bool;
    extra:    str;
    capitals: bool;
    shouts:   bool;
    calls:    bool;
    spans:    bool;
}
```

how one language is colored

| Field | Type | |
| :--- | :--- | :--- |
| `words` | `Vector[Word]` | the words it colors, in byte order once sealed |
| `regions` | `Vector[Region]` | its comments and strings |
| `marks` | `Vector[Mark]` | its marks |
| `follows` | `Vector[Follow]` | what a word is by the mark after it, tried before the shape of the word |
| `leads` | `Vector[Lead]` | what a word is by the mark before it, tried before the words it colors |
| `numbers` | `bool` | a word that starts with a digit is a number |
| `fold` | `bool` | its words are the same in capitals and small letters, and are added in small |
| `extra` | `str` | bytes that are part of a word beside letters, digits and _, or nil |
| `capitals` | `bool` | a Capitalized word is a type |
| `shouts` | `bool` | an UPPER_CASE word is a constant |
| `calls` | `bool` | a word followed by ( is a function |
| `spans` | `bool` | some region runs past the end of a line, so lines have a state |

## Functions

### class_named

```mach
pub fun class_named(name: str) usize
```

the class with a name, or CLASSES for no such name

### init

```mach
pub fun init(sx: *Syntax)
```

a syntax that colors nothing, to add to

### free

```mach
pub fun free(sx: *Syntax)
```

release everything a syntax holds

### word

```mach
pub fun word(sx: *Syntax, text: str, class: Class, first: bool)
```

add a word of a class, kept in order. one added twice keeps its first class

| Parameter | |
| :--- | :--- |
| `first` | it is that only as the first thing on its line |

### words

```mach
pub fun words(sx: *Syntax, list: str, class: Class)
```

add every word of a space-separated list

### region

```mach
pub fun region(sx: *Syntax, r: Region)
```

add a region, its marks copied. regions are tried in the order they are added, and of
two that open at one place the one with the longer mark is taken

### mark

```mach
pub fun mark(sx: *Syntax, m: Mark)
```

add a mark, its lead copied

### follow

```mach
pub fun follow(sx: *Syntax, f: Follow)
```

add what a word is when a mark follows it, the mark copied

### lead

```mach
pub fun lead(sx: *Syntax, l: Lead)
```

add what a word is when a mark comes before it, the mark copied

### extra

```mach
pub fun extra(sx: *Syntax, bytes: str)
```

the bytes beside letters, digits and _ that are part of a word, copied

### scan

```mach
pub fun scan(sx: *Syntax, s: *u8, n: usize, state: State, out: *Class) State
```

give every byte of one line its class

| Parameter | |
| :--- | :--- |
| `sx` | how the language is colored, or nil for a language that is not |
| `s` | the line |
| `n` | its length in bytes |
| `state` | the state the line before left, 0 for the first |
| `out` | receives n classes, or nil when only the state the line leaves is wanted |
| **returns** | the state this line leaves the next |

