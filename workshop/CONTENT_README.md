# Friend View 1.4.2

Observe a friend's co-op play in Slay the Spire 2: combat, reward choices, shops, dialogue, predictions, rest sites, relic choices outside treasure rooms and supported card screens. All players need matching game and mod versions. Build target: v0.111.1, Godot 4.5.1 / .NET 9.

Use the small eye beside a friend to observe. Click it again or click the observed avatar to exit. Disable the separate button to enter through player avatars; unavailable inactive observation preserves normal player details. Eyes appear together, turn purple while loading, green while active, and disable when unavailable. Scene fades cover them.

Undoing End Turn while watching a friend returns you to your own hand. Turn off **Exit on Undo End Turn** under Settings → Friend View to keep watching. This works with both manual and automatic viewing. All six options default to on. Existing choices are preserved. English and Russian labels and tooltips are included.

Native watched-player health, block, powers, Osty, stars and orbs are displayed. Intent damage, stolen cards and target-aware card previews use the watched perspective. Cross observation publishes each player's underlying own screen. Pile/deck inspection is independent; Back/Esc closes that inspection first. Settings preserve DEMO. Treasure rooms prohibit DEMO until leaving. Turning Follow Combat off lets you inspect/select mirrored cards locally without playing them.

Controller actions and glyphs follow the game's current remapping. Select enters or switches; cancel exits; confirm previews upgraded reward cards. In combat, confirm still belongs to your own End Turn action. Hints appear to the right of the eye.

The header shows the observed player's portrait with an icon-only badge, HP, gold, potions, relics and deck count. The deck button opens their deck. Map and settings use your own native screens. A watched player opening the map opens your shared native map. Card/potion arrows resolve the actual target; consumed potions disappear after the game's state update.

Observation cannot play cards, buy items, claim rewards or use the friend's potions. Activity rendering uses bounded asset/text/geometry state only while watched, with changed elements at most twice per second. No screen images or desktop capture are sent. Unknown windows close DEMO. Existing windows adapt to supported visual elements; new drawing methods require validation after game updates. Card-list and dialogue hover animate locally from the existing cursor stream; stable particles and Spine tracks continue between updates. The decorative merchant hand is omitted in DEMO. Decorative effect phases can differ.

## Install and remove

Subscribe and enable Friend View in the built-in loader, or copy this folder into the game's mods directory while the game is closed. No external loader is needed. Internal mod ID remains Sts2Demo; avoid duplicate manual and Workshop installations. Disable/unsubscribe or remove only this mod's folder to uninstall.

The normal profile is used only when Friend View is the sole successfully loaded cosmetic mod. Other mods or load errors retain native modded-profile isolation. This choice is fixed until restart. No save copying or merging is performed; MODDED remains visible. Settings live in friend-view.cfg in the game's data directory.

## Validation and credits

The isolated game lab tests manual and automatic viewing, local and remote undo, card selection, and the saved preference. It uses synthetic peers. Live Steam co-op and physical Steam Deck controls still need separate testing. See the [settings guide](https://github.com/TselAnton/SlayTheSpire2TogetherMod/blob/v1.4.2/docs/SETTINGS.md) and [release report](https://github.com/TselAnton/SlayTheSpire2TogetherMod/blob/v1.4.2/docs/RELEASE_1.4.2.md).

Own code: MIT, Anton-PC; developed with OpenAI Codex. Analysis and packaging: Universal Modder and ILSpy; Harmony from the installation and Godot.NET.Sdk. Native loader reference: https://github.com/jiegec/STS2FirstMod. Game resources belong to Mega Crit and are resolved from the installation, never redistributed. No AI-generated in-game art/audio. The existing Workshop cover was generated separately with OpenAI imagegen.
