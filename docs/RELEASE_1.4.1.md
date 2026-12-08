# Friend View 1.4.1 — compatibility with Slay the Spire 2 v0.111.1

Prepared on 2026-12-08 on `codex/compat-1.4.1`, then published at the author's
request to [GitHub](https://github.com/TselAnton/SlayTheSpire2TogetherMod/releases/tag/v1.4.1)
and [Steam Workshop](https://steamcommunity.com/sharedfiles/filedetails/?id=3819332749).
Tag `v1.4.1` points to `f0ff855`; the compatibility implementation is `e838064`.
The four GitHub asset digests match the local files. The Workshop update changed
content, description and patch notes only; the primary cover URL and all seven
ordered gallery entries match the pre-publication snapshot exactly. Archived
reports describe the pre-publication state and were not rewritten after release.

## Root cause and adaptation

The installed Steam build is v0.111.1 (`cc1f9462`, Steam build 26655341).
Friend View 1.4.0 targeted v0.107.1. Rebuilding unchanged source against the
installed game produced 16 compiler errors. These are binary API breaks, not
evidence of slow networking: both room observers subscribed to the old
`RunLobby.PlayerRejoined` signature and queried the removed
`ConnectedPlayerIds` property. Input mode and confirmation APIs also changed.
The original third-party report is nonspecific. The isolated game reproduced two
additional hard failures: Harmony aborted mod initialization because
`GetProfileDir` gained an overload, and the room observer disabled itself when
it could not find the removed `%ControllerIcon` in the game's upgrade control.
The fix pins the one-argument profile method (preserving explicit native profile
overrides) and uses the new `NHotkeyIcon`, including keyboard-only mode.

| Area | Adaptation | Validation |
| --- | --- | --- |
| Connected peers | `PlayerIds` and `RunLobbyPlayer` rejoin event | Native disconnect/rejoin packets clear stale frames and restore observation |
| Input | Native `NHotkeyIcon`; `ui_confirm` versus `ui_end_turn` | Keyboard-only glyph, controller entry/exit/remapping, local end-turn and reward upgrade checks passed |
| Spine animation | Set animation, then read/dispose current track | 10 stress cycles / 20 scene replacements with projection and forced GC passed |
| Startup | Retain deferred native teardown at the new Sentry SDK bridge call | 8/8 native-backend startup audits passed: 4 OpenGL, 4 Direct3D 12 |

## Verification results

Production and laboratory builds against the installed game completed with zero
warnings and zero errors. The private lab's main assembly and PCK hashes match
the installed Steam files.

- 160 protocol/state assertions and 22 bootstrap/profile assertions passed.
- The complete native game run reached `1.4.1 LAB FINISHED` with 127 PASS assertions.
  It covered combat, player-specific health/pets/stars/orbs, piles, target previews,
  potions, rewards, card selection, shop, events, crystal sphere, rest site, map,
  treasure exclusion, settings, disconnect/rejoin and input restoration.
- Four synthetic players exercised automatic switching, including the fourth player,
  and cross-observation publication. Keyboard-only and controller input fixtures
  exercised native glyphs, remapping, entry/exit, confirmation and local end turn.
- Ten stress cycles replaced 20 native scenes while entering/exiting projections
  and forcing garbage collection.
- Eight startup runs reached the main menu and exited with code 0. Each verified
  that managed reporting shuts down immediately and native Sentry teardown occurs
  after signal dispatch. Native Sentry was enabled in this isolated audit, with a
  loopback reporting endpoint. Four runs used OpenGL and four used Direct3D 12.
- Final full, stress and startup logs contain no engine/mod ERROR or FAIL markers.
  Native asset-cache warnings remain; they did not fail these runs.
- 134 game screenshots, including 38 original/DEMO comparison pairs, were reviewed
  in contact sheets. No new overlap, font/icon mismatch, exposed controls on the
  black transition, stale health bar or incorrect reward owner was found in the
  covered scenarios. Decorative animation phases can differ between paired frames.

The updated game loads common assets after the main menu first appears. The lab
now waits for that loading to finish before replacing scenes or quitting. This
removed intermittent `Invalid Task ID` errors caused by the old test sequence;
it is a test-harness adaptation, not a claimed production crash fix.

## Package and evidence

The frozen production DLL used by all final game runs is packaged without a rebuild:

```text
SHA256 Sts2Demo.dll
D991F51180B2670A1B15E9447EF4A6C865087598D11C3E8772883CE7A8605951
```

- `dist/FriendView-1.4.1.zip`: mod DLL, manifest, license and project documentation.
- `dist/FriendView-1.4.1-validation.zip`: gallery, screenshots, manifests and logs.
- `artifacts/validation-1.4.1/index.html`: local original/DEMO comparison gallery.
- `artifacts/validation-1.4.1/pre-release-checks.txt`: package lint, version and hash checks.

The release check compares the ZIP and Workshop staging DLL to the frozen candidate,
checks the four-file Workshop allowlist and portable ZIP paths, and rejects game
files in the staged mod. Neither lab assemblies nor decompiled game code are shipped.
Every co-op participant needs Friend View 1.4.1 on game v0.111.1. For manual testing,
avoid loading a second copy of Friend View from Workshop at the same time.

## Limits

Evidence is kept in `artifacts/validation-1.4.1`; prior release evidence is preserved.
The lab uses a separate profile and a private game copy; the installed game and
the user's saves were not modified. Local fixtures exercise the native game and
serialized mod packets, but do not replace a real Steam session on multiple
computers or a physical-controller playthrough. Linux/Steam Deck and every branch
of every event were not tested. Eight successful launches do not rule out all
intermittent crashes. Compatibility with older or future game builds is not claimed.
The original third-party report has no detailed reproduction steps, so the two
reproduced failures above explain a matching symptom rather than identifying
that reporter's exact failure with certainty.
