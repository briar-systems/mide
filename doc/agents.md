# Agents in mide

mide speaks the [model context protocol](https://modelcontextprotocol.io), so an agent can work in the editor you're watching. It presses keys, edits documents, runs commands and draws, all on screen, and you can take over at any moment.

## Turning it on

MCP is off until you turn it on, with "MCP: Turn On or Off" in the palette or in your settings:

```toml
[mcp]
enabled = true
```

Only your own settings can turn it on. A folder's `.mide.toml` can't. The status bar shows `mcp on`, and how many agents are connected.

Then register mide with the agent. `mide mcp` is the server, and it's the same binary. For Claude Code:

```sh
claude mcp add --scope user mide -- mide mcp
```

With several editors running, a call goes to the one with a folder that holds the agent's working folder, and every tool takes an `instance` to name one.

## What an agent sees and does

An agent has a cursor of its own, drawn in blue beside yours. It never moves your cursor or scrolls your view. Each change it makes is one step that `Ctrl+Z` takes back, and stays unsaved until it saves.

To watch an agent, click on "1 agent" in the status bar, or run "Agent: Follow in the Agent File View, or Stop". The Agent File view opens beside your documents and shows the file the agent is in, where its cursor is, as it reads and changes things. Your own files stay as you have them and you can go on working. The view is a tab like any other, so you can move it, beside the Agent Shell for one. It only scrolls: `Enter` or a double click opens the file in a tab of your own, at the same place. Scroll it and it stays where you are for a few seconds, whatever the agent does. A second click on "1 agent, following" closes it.

With several agents, a row of their names runs along the top. Latest goes to whichever acted last, once the one on view has been still for three seconds, and a click on a name, or scrolling, stays with that one. Agents that work through one client are told apart by the `name` they give with `read`, `replace`, `write`, `edit` and `cursor`, the same as for `shell`.

The first tools are your own eyes and hands. They act on the pane you're in, as your keyboard and mouse do.

| | |
|---|---|
| `screen` | the screen as text, with its size, the cursor, and optionally the styles |
| `keys` | press chords in order, as `ctrl+p` or `alt+left` |
| `type`, `paste` | type text a key at a time, or paste it whole |
| `mouse` | click, double click, drag or scroll at a cell |
| `wait` | wait for text to appear or go, for a build or a program to end, or for a time |
| `instances` | the editors running with MCP on |

The rest work by name and need no screen.

| | |
|---|---|
| `state` | the project, panes, tabs, cursors, open documents and their versions, what's running, any open box |
| `commands`, `run` | list every command, run one by name |
| `open`, `read` | show a file to you, in what your `open_with` chooses or the opener `with` names, read a document, a file, a terminal or a view |
| `replace`, `edit`, `write`, `save` | change a document by text or by place, give a file all its text, save it |
| `cursor` | put the agent's cursor somewhere, or select with it |
| `user` | where you are and what you've selected, and with `wait` your next move |
| `files`, `search` | the folder's files, and the lines that hold some text or match a pattern |
| `problems`, `code` | the errors and warnings, and what the language server knows of a name |
| `shell` | run a command line and get its output, or leave it running in a tab |
| `canvas`, `canvas_input` | draw in a canvas pane, and read what you did there |

`search` finds text as it's written, or with `regex` a pattern in [RE2's syntax](https://github.com/briar-systems/mach-regex/blob/main/doc/guide/syntax.md), a line at a time. It searches open files as the editor holds them, unsaved changes and all. It and `files` stay out of folders whose names start with a dot unless `hidden` is set, and out of the ones your `finder_skip` setting names, build output and dependencies, unless `ignored` is. They never go into `.git`.

With [several folders](usage.md#several-folders) open, `state` lists them, paths start with their folder's name, and `files` and `search` go through all of them unless `folder` names one, or a folder in one. `shell` starts in the first folder unless `folder` says where, whatever you're looking at, so it doesn't move under the agent.

`open` shows a file in a [preview tab](usage.md#preview-tabs), which the next file looked at takes over, unless `keep` is set. While you follow an agent, it's shown in the Agent File view instead.

`read` gives 400 lines unless `count` says otherwise, and with `max_bytes` no more than that many bytes, for a client that puts long answers aside. A cut answer ends by saying which line is next.

`replace` takes one `old` and `new`, or a list of them as `edits`, made as one undo step or not at all. A file that isn't open is changed without a tab, and its undo is there when you open the file, for the last 64 changed this way. A file the agent leaves unsaved has a tab until it's saved, and keeps it if you've looked at it. With `tab`, the file is opened in a tab behind what you're looking at.

What agents run shows in one tab, Agent Shell. Each agent has a shell of its own there, under the name its client gives. An agent can give `shell` a `name`, and those commands go to a shell called that, which is how to tell apart the agents that work through one client. With several shells, a row of their names runs along the top. `▸` marks one with a command running, and `•` one that wrote something you haven't seen. The view shows the shell a command last started in until you click a name, and Latest goes back to that. `+3` at the end says three names don't fit, and a click there goes to the next of them. A middle click lets go of a shell with nothing running, as "Agent Shell: Close Idle Shells" does for all of them. Closing the tab loses nothing: the next command opens it again, or "View: Agent Shell" does.

`shell` waits up to a minute for a command, and one still running then is left to run. With `until_exit` the answer comes when the command ends, however long that is, and the agent can go on asking for other things meanwhile, ending the command among them.

Changes carry the document version they were read at, and a stale one is refused. Lines and columns in documents count from 1.

To keep an agent working where you can see it, start it with its own file and shell tools off. For Claude Code that is `claude --disallowedTools "Read,Edit,Write,Glob,Grep,Bash"`.

## Canvases

A canvas is a pane an agent or a program draws in: a diagram, a board, a plot, a game. It's a grid of cells, and each cell is also two pixels, one over the other, so 80 by 24 cells is 80 by 48 pixels in full color.

Everything is JSON, one message a line:

| Message | Does |
|---|---|
| `{"text":"hi","at":[2,1],"fg":"#ff00ff","bold":true}` | writes text |
| `{"fill":[x,y,w,h],"bg":"#202020","ch":"."}` | fills a rectangle of cells |
| `{"px":"<base64 RGB>","at":[x,y],"size":[w,h]}` | sets pixels, three bytes each |
| `{"cells":{"at":[x,y],"size":[w,h],"text":"...","fg":"...","bg":"...","attrs":"..."}}` | sets a rectangle of cells whole |
| `{"read":[x,y,w,h]}` | answers with those cells |
| `{"clear":true}`, `{"title":"..."}` | clears it, names its tab |

What you do in it comes back the same way: `{"text":"a"}`, `{"key":"enter"}`, `{"paste":"..."}`, `{"press":"left","at":[12,3]}`, `{"release":...}`, `{"drag":...}`, `{"wheel":"up","at":[12,3]}` and `{"size":[80,24]}`.

Any program can draw in one. It prints messages on its output and reads what you do on its input:

```sh
mide canvas -- python3 doc/torus.py
```

That opens a canvas and runs the command in it, the way the banner was made. `mide canvas 3 -- <command>` uses canvas 3, and `mide canvas new` with no command joins its own input and output to a new one. The tab shows `▸` while the program runs and `■` when it has ended, and "Canvas: Run Its Program Again" restarts it.

[`torus.py`](torus.py) is a complete example: a raymarched torus that turns by itself, follows a mouse drag, zooms on the wheel, and pauses on `space`. It needs numpy.

## Not there yet

- An agent has one cursor, where you can have many.
- `mide canvas` reaches an editor only while MCP is on.
