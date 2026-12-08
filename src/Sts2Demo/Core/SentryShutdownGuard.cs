using System.Reflection;
using System.Reflection.Emit;
using Godot;
using HarmonyLib;

namespace Sts2Demo.Core;

// The game closes Sentry from an async startup continuation in process_frame.
// Native close() releases SentryGodotLogger while Godot is still iterating a
// copy of that signal's callbacks. Even Callable.IsValid then dereferences the
// freed logger. Keep the game's reporting policy and managed shutdown intact;
// only move native destruction past the current signal emission.
// v0.111.1 moved native teardown from SentryService to Sentry.Godot's bridge.
[HarmonyPatch]
internal static class SentryShutdownGuard
{
    private static readonly MethodInfo NativeCall = AccessTools.Method("Sentry.Godot.Interop.NativeBridge:CloseNativeSdk");
    private static readonly MethodInfo DeferredCall = AccessTools.Method(typeof(SentryShutdownGuard),
        nameof(DeferNativeShutdown));

    static MethodBase TargetMethod() => AccessTools.Method("Sentry.Godot.SentrySdk:Close");

    static IEnumerable<CodeInstruction> Transpiler(IEnumerable<CodeInstruction> instructions)
    {
        foreach (var instruction in instructions)
        {
            if (instruction.Calls(NativeCall))
            {
                // Both calls are void and parameterless. Preserve labels/exception blocks.
                instruction.opcode = OpCodes.Call;
                instruction.operand = DeferredCall;
            }
            yield return instruction;
        }
    }

    internal static void DeferNativeShutdown()
    {
        if (Engine.GetMainLoop() is SceneTree)
            Callable.From(() => { NativeCall.Invoke(null, null); }).CallDeferred();
        else NativeCall.Invoke(null, null);
    }
}
