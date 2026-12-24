[mide](../README.md) / **core**

# mide.core

| Module | |
| :--- | :--- |
| [`app`](app.md) | the editor's state and the operations on it that every part shares |
| [`calls`](calls.md) | ordered callbacks and file events for extensions |
| [`choices`](choices.md) | what an empty pane can be given to show, grouped and narrowed by a search |
| [`commands`](commands.md) | the commands: everything a key, the palette or a menu can do, as one table |
| [`config`](config.md) | settings: one record, filled from defaults, then the user's file, then the project's own, then the folder's |
| [`disk`](disk.md) | disk: a document against the file it was read from |
| [`docs`](docs.md) | the open documents: opened, found, shown, renamed and saved |
| [`editing`](editing.md) | what the commands that act on the shown document do: typing's relatives, the clipboard, undo, and what is asked of the language server about the cursor |
| [`files`](files.md) | the file tree: a directory read as it is opened, as the tree widget's source |
| [`filing`](filing.md) | filing: making, renaming, moving and deleting files and folders from the file tree |
| [`folders`](folders.md) | the folders a window has open, and how the paths in them are named and typed |
| [`kept`](kept.md) | what a project keeps of the editor, as the text of its state file and back |
| [`keymap`](keymap.md) | key chords: reading "ctrl+shift+p", showing one, and the table from chord to command |
| [`openers`](openers.md) | openers: extensions that open files in views of their own, in place of a text document |
| [`panels`](panels.md) | panels: the views extensions fill with rows |
| [`projects`](projects.md) | the projects: folders kept with where their work was left off, named in an index |
| [`runner`](runner.md) | what the editor runs: the tasks, as chains of what each needs, and the debugger |
| [`setfile`](setfile.md) | a settings file as the editor changes it: its text read from the tab it is open in or from the disk, and put back where it came from |
| [`tasks`](tasks.md) | the tasks: what the editor builds, tests and runs for a project, each named, with the tasks it needs first |

