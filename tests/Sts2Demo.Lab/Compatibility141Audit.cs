using Godot;
using HarmonyLib;
using MegaCrit.Sts2.Core.ControllerInput;
using MegaCrit.Sts2.Core.Entities.Multiplayer;
using MegaCrit.Sts2.Core.Logging;
using MegaCrit.Sts2.Core.Multiplayer.Messages.Lobby;
using MegaCrit.Sts2.Core.Nodes.CommonUi;
using MegaCrit.Sts2.Core.Runs;
using Sts2Demo;
using Sts2Demo.Networking;

namespace Sts2DemoLab;

public partial class LabOracle
{
    private async Task Audit141Compatibility()
    {
        var demo = DemoController.Current!;
        var lobby = RunManager.Instance.RunLobby!;
        if (!demo.EnterDemo(2)) throw new Exception("Compatibility fixture cannot observe peer");
        Net.Inject(new PlayerLeftMessage(2), 1);
        if (DemoController.IsViewing || lobby.PlayerIds.Contains(2UL) || RewardDemoController.Current!.CanObserve(2))
            throw new Exception("Disconnected peer retained observation/availability");
        Net.Inject(new PlayerRejoinedMessage { player = new RunLobbyPlayer { id = 2, isModded = true } }, 1);
        if (!lobby.PlayerIds.Contains(2UL)) throw new Exception("Rejoined peer missing from native lobby");
        foreach (var observer in new object[] { demo, RewardDemoController.Current! })
            foreach (string field in new[] { "_presence", "_frames" })
                if (((System.Collections.IDictionary)AccessTools.Field(observer.GetType(), field).GetValue(observer)!).Contains(2UL))
                    throw new Exception("Rejoined peer retained stale " + field);
        Net.Inject(new DemoPresenceMessage { ProtocolVersion = 1, Sequence = ++_sequence,
            Location = RunManager.Instance.DebugOnlyGetState()!.RunLocation }, 2);
        if (!demo.EnterDemo(2)) throw new Exception("Rejoined peer cannot be observed after fresh presence");
        demo.ExitDemo();
        Log.Info("[DemoLab] PASS 1.4.1: native disconnect/rejoin messages clear observation and stale state; fresh peer presence restores entry.");

        var manager = NControllerManager.Instance!;
        var inputMode = AccessTools.Property(typeof(NControllerManager), nameof(NControllerManager.InputType));
        var original = manager.InputType;
        try
        {
            inputMode.SetValue(manager, InputType.KeyboardOnlyMode);
            var eye = RewardDemoController.Current!.GetNode<TextureButton>("AvatarDemoEye_2");
            eye.GrabFocus();
            await ToSignal(GetTree(), SceneTree.SignalName.ProcessFrame);
            await ToSignal(GetTree(), SceneTree.SignalName.ProcessFrame);
            var hint = eye.GetNode<NHotkeyIcon>("DemoControllerHint");
            if (!hint.IsVisibleInTree() || !hint.GetNode<Control>("%KeyboardIcon").IsVisibleInTree()
                || hint.GetNode<Control>("%ControllerIcon").IsVisibleInTree())
                throw new Exception("Native keyboard-only hint was not selected");
            await Capture("141-keyboard-only");
            Log.Info("[DemoLab] PASS 1.4.1: keyboard-only mode displays the native keyboard hint beside Friend View.");
        }
        finally { inputMode.SetValue(manager, original); }
    }
}
