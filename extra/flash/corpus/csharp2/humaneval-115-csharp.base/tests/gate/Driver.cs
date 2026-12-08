// canary: sprint-corpus-b17eb21e-fcf0-48dc-930f-fad4c058f468
using System.Collections;
using System.Runtime.CompilerServices;
using System.Text.Json;

internal static class CardDriver
{
    private static object? JsonValue(object? value)
    {
        if (value is ITuple tuple)
            return Enumerable.Range(0, tuple.Length).Select(i => JsonValue(tuple[i])).ToArray();
        if (value is IDictionary map)
        {
            var result = new Dictionary<string, object?>(StringComparer.Ordinal);
            foreach (DictionaryEntry entry in map)
                result.Add((string)entry.Key, JsonValue(entry.Value));
            return result;
        }
        if (value is IEnumerable items && value is not string)
            return items.Cast<object?>().Select(JsonValue).ToArray();
        return value;
    }

    private static string Call(Func<object?> call, bool acceptsError)
    {
        object? value;
        try { value = call(); }
        catch (ArgumentException) when (acceptsError) { return JsonSerializer.Serialize(new { e = 1 }); }
        catch (Exception e) { return JsonSerializer.Serialize(new { x = e.GetType().Name }); }
        try { return JsonSerializer.Serialize(new { v = JsonValue(value) }); }
        catch (Exception e) { return JsonSerializer.Serialize(new { x = e.GetType().Name }); }
    }

    private static void Main()
    {
        var output = Console.Out;
        Console.SetOut(Console.Error);
        void One(string id, bool acceptsError, Func<object?> call) =>
            output.WriteLine("@@case " + id + " " + Call(call, acceptsError));
        var abi_max_fill = new Func<long[][], long, long>(Solution.@max_fill).Method;
        if (!abi_max_fill.IsPublic || abi_max_fill.ReturnType != typeof(long) || !abi_max_fill.GetParameters().Select(p => p.ParameterType).SequenceEqual(new Type[] { typeof(long[][]), typeof(long) }))
            throw new InvalidOperationException("Signature differs from the declared interface.");
        One("p000", false, () => Solution.@max_fill(new long[][] { new long[] { 0L, 0L, 1L, 0L }, new long[] { 0L, 1L, 0L, 0L }, new long[] { 1L, 1L, 1L, 1L } }, 1L));
        One("p001", false, () => Solution.@max_fill(new long[][] { new long[] { 0L, 0L, 1L, 1L }, new long[] { 0L, 0L, 0L, 0L }, new long[] { 1L, 1L, 1L, 1L }, new long[] { 0L, 1L, 1L, 1L } }, 2L));
        One("p002", false, () => Solution.@max_fill(new long[][] { new long[] { 0L, 0L, 0L }, new long[] { 0L, 0L, 0L } }, 5L));
        One("p003", false, () => Solution.@max_fill(new long[][] { new long[] { 1L, 1L, 1L, 1L }, new long[] { 1L, 1L, 1L, 1L } }, 2L));
        One("p004", false, () => Solution.@max_fill(new long[][] { new long[] { 1L, 1L, 1L, 1L }, new long[] { 1L, 1L, 1L, 1L } }, 9L));
        One("p005", false, () => Solution.@max_fill(new long[][] { new long[] { 1L } }, 1L));
        One("p006", false, () => Solution.@max_fill(new long[][] { new long[] { 1L } }, 5L));
        One("p007", false, () => Solution.@max_fill(new long[][] { new long[] { 0L } }, 1L));
        One("p008", false, () => Solution.@max_fill(new long[][] { new long[] { 1L } }, 10L));
        One("p009", false, () => Solution.@max_fill(new long[][] { new long[] { 1L, 0L } }, 6L));
        One("p010", false, () => Solution.@max_fill(new long[][] { new long[] { 1L, 1L, 1L } }, 2L));
        One("p011", false, () => Solution.@max_fill(new long[][] { new long[] { 0L, 0L, 0L } }, 2L));
        One("p012", false, () => Solution.@max_fill(new long[][] { new long[] { 1L, 1L, 1L } }, 4L));
        One("p013", false, () => Solution.@max_fill(new long[][] { new long[] { 0L, 0L, 0L } }, 7L));
        One("p014", false, () => Solution.@max_fill(new long[][] { new long[] { 0L, 0L, 0L } }, 3L));
        One("p015", false, () => Solution.@max_fill(new long[][] { new long[] { 0L, 0L, 0L } }, 6L));
        One("p016", false, () => Solution.@max_fill(new long[][] { new long[] { 1L, 1L, 1L } }, 7L));
        One("p017", false, () => Solution.@max_fill(new long[][] { new long[] { 1L, 1L, 1L } }, 1L));
        One("p018", false, () => Solution.@max_fill(new long[][] { new long[] { 1L, 1L, 1L } }, 6L));
        One("p019", false, () => Solution.@max_fill(new long[][] { new long[] { 1L, 1L, 0L } }, 2L));
        One("p020", false, () => Solution.@max_fill(new long[][] { new long[] { 0L, 0L, 0L, 0L } }, 1L));
        One("p021", false, () => Solution.@max_fill(new long[][] { new long[] { 0L, 0L, 0L, 0L } }, 3L));
        One("p022", false, () => Solution.@max_fill(new long[][] { new long[] { 0L, 0L, 0L, 0L } }, 4L));
        One("p023", false, () => Solution.@max_fill(new long[][] { new long[] { 0L, 0L, 0L, 0L } }, 5L));
        One("p024", false, () => Solution.@max_fill(new long[][] { new long[] { 1L, 1L, 1L, 1L } }, 7L));
        One("p025", false, () => Solution.@max_fill(new long[][] { new long[] { 1L, 0L, 0L, 0L } }, 1L));
        One("p026", false, () => Solution.@max_fill(new long[][] { new long[] { 0L, 0L, 0L, 0L } }, 6L));
        One("p027", false, () => Solution.@max_fill(new long[][] { new long[] { 1L, 1L, 1L, 1L } }, 6L));
        One("p028", false, () => Solution.@max_fill(new long[][] { new long[] { 0L, 0L, 0L, 1L } }, 1L));
    }
}
