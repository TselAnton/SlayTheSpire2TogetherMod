# Friend View settings

Finished your turn and wondering what your friend is planning? Friend View lets you watch their side of a Slay the Spire 2 co-op run: the cards in their hand, the rewards they are choosing, their shop, events and rest sites. See their health, relics, potions and character abilities while you talk through the next move, then return to your own screen whenever you like. You can both watch each other, too; each view shows the other player's own game.

Click the eye beside a friend to start watching. Click it again, click the watched friend's avatar, or press Esc / controller Cancel to return. If you open a deck or pile, Back closes that window first. Opening settings keeps your view in place.

Open **Settings → Friend View**. All six options default to **On** for a new installation. Existing saved choices are preserved. The mod includes English and Russian labels and native tooltips.

![Default settings](images/settings/00-defaults.png)

## Show Friend View Button

On: a small eye button appears beside each friend in the player list. Click it to watch them. Off: click their avatar instead. If viewing is unavailable, the avatar opens the usual player details.

![Show Friend View Button and tooltip](images/settings/01-button.png)

## Exit When All Turns End

On: return to your own screen when everyone has finished their turn. Off: keep watching through the enemy turn, unless another exit condition applies.

![Exit When All Turns End and tooltip](images/settings/02-exit-turn.png)

## Auto Watch After My Turn

On: after you end your turn, start watching the first friend who is still playing. When they finish, move on to the next unfinished player. Leaving Friend View yourself pauses automatic watching until your next turn. Off: choose who to watch manually.

![Auto Watch After My Turn and tooltip](images/settings/03-auto-watch.png)

## Exit on Undo End Turn

When you undo ending your turn, Friend View returns to your hand. This works whether you started watching manually or automatically. Turn this option off to keep watching. A friend's undo never closes your view. The option defaults to **On** even when upgrading from a version that lacks the `auto_exit_on_undo` setting.

![Exit on Undo End Turn and tooltip](images/settings/06-exit-undo.png)

## Exit When Room Is Complete

On: return to your own screen as soon as the watched friend can press Continue to leave the room. Off: keep watching until you leave the view or the game changes to a screen that cannot be watched.

![Exit When Room Is Complete and tooltip](images/settings/04-exit-room.png)

## Follow Combat Interactions

On: see which cards your friend hovers over, selects and aims at a target. Off: hover over and select their cards yourself to read them, without changing what your friend is doing. You still see cards being played, but cannot play their cards or use their potions.

![Follow Combat Interactions and tooltip](images/settings/05-follow-cards.png)

## Availability

Everyone in the lobby needs the same game and Friend View version. Subscribe and enable the mod in the game's built-in mod menu; avoid installing a second manual copy. Tested with game v0.111.1. Treasure rooms and unsupported screens temporarily disable viewing. The map remains your shared map. The decorative merchant hand is hidden while watching.

Own code: MIT. Developed with OpenAI Codex, using Universal Modder, ILSpy and Harmony. Game art belongs to Mega Crit; the mod loads it from your installation. Workshop screenshots captured in game.
