[mide](../README.md) / [ui](README.md) / **choosing**

# mide.ui.choosing

Run: Choose What Runs and Test: Choose the Tests: the run or the test the user picks from
those the settings have, kept with the project

each run is listed with what it starts and the file it is from, or the extension that offered
it. what the build wrote is chosen as no run at all. a new one is begun in the project's own
settings or the folder's .mide.toml, an offered run can be kept in the project's own, and a
run from the project's own in the folder's, to share. a choice in a folder that is not a
project makes it one, so the choice is kept.

Source: [`src/ui/choosing.mach`](../../../src/ui/choosing.mach)

| Functions | |
| :--- | :--- |
| [`declare`](#declare) | add the commands to the table, which cannot name them itself: they reach the prompt |

---

## Functions

### declare

```mach
pub fun declare()
```

add the commands to the table, which cannot name them itself: they reach the prompt

