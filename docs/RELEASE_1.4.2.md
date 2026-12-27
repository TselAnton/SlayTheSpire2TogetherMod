# Friend View 1.4.2 for Slay the Spire 2 v0.111.1

Undoing End Turn while watching a friend returns you to your own hand.
Disable **Exit on Undo End Turn** under **Settings → Friend View** to keep watching.
The option defaults to on for new installations and for existing configurations
that lack `auto_exit_on_undo`. Previous settings are preserved.

The combat observer listens to `CombatManager.PlayerUnendedTurn` and checks
the local player's network ID. It closes both the combat view and the friend's
card selection view on the next observer update, respecting open local inspectors.
Normal round transitions still use **Exit When All Turns End**. The update
requires no changes to network messages. All players should use Friend View 1.4.2.

## Verification

The release DLL was built for game v0.111.1 (`cc1f9462`), Godot 4.5.1 and .NET 9.
Its SHA-256 is `A51A7ADC8CC02B200723FC52A482A6112886541952AE78BB9C684E64FE522DFB`.

The isolated game lab runs with four synthetic players and Steam disabled.
It exercises the native End Turn button for manual observation, the game's undo
event during automatic observation and card selection, the opt-out setting,
another player's undo, and automatic viewing after ending the same turn again.

- 160 protocol and state assertions and 22 bootstrap and profile assertions passed.
- All 130 in-game checks passed, including persistence after switching off the new option.
- The lab captured 135 screenshots, including 38 pairs comparing native and observed views.
- Ten stress cycles completed 20 scene replacements with forced garbage collection.
  The full game and stress logs contained no error or failure markers.
- All eight isolated launches reached the menu and exited with code 0. Four used
  OpenGL and four used Direct3D 12. All passed the managed and native shutdown checks.
- The ZIP and four-file Workshop package contain the same tested DLL. The package check
  reported no failures or warnings.

## Startup diagnostics and remaining coverage

The separate startup logs contain engine errors. All four Direct3D 12 runs logged
a Sentry native close error (code 1), two OpenGL runs logged `Invalid Task ID`,
and all eight logged resources still in use at exit. The same diagnostics occur in
the archived 1.4.1 test logs. No crash was observed. The startup checks verify
the order of shutdown callbacks, menu arrival and exit status, and do not rule
out intermittent failures.

Live Steam multiplayer across separate machines, physical controllers and Steam Deck
were not tested. See [the co-op checklist](COOP_TEST.md) for those scenarios.
