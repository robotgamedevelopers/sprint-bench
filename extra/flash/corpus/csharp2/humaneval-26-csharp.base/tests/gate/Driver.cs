// canary: sprint-corpus-10c915a3-c1d2-4bb9-98fb-fb9d8ab8df42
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
        var abi_remove_duplicates = new Func<long[], long[]>(Solution.@remove_duplicates).Method;
        if (!abi_remove_duplicates.IsPublic || abi_remove_duplicates.ReturnType != typeof(long[]) || !abi_remove_duplicates.GetParameters().Select(p => p.ParameterType).SequenceEqual(new Type[] { typeof(long[]) }))
            throw new InvalidOperationException("Signature differs from the declared interface.");
        One("p000", false, () => Solution.@remove_duplicates(new long[] {  }));
        One("p001", false, () => Solution.@remove_duplicates(new long[] { 1L, 2L, 3L, 4L }));
        One("p002", false, () => Solution.@remove_duplicates(new long[] { 1L, 2L, 3L, 2L, 4L, 3L, 5L }));
        One("p003", false, () => Solution.@remove_duplicates(new long[] { 1L }));
        One("p004", false, () => Solution.@remove_duplicates(new long[] { 1L, 1L }));
        One("p005", false, () => Solution.@remove_duplicates(new long[] { 2L, 2L, 2L }));
        One("p006", false, () => Solution.@remove_duplicates(new long[] { 1L, 1L, 1L }));
        One("p007", false, () => Solution.@remove_duplicates(new long[] { 10L, 10L }));
        One("p008", false, () => Solution.@remove_duplicates(new long[] { 2L, 2L, 4L }));
        One("p009", false, () => Solution.@remove_duplicates(new long[] { 2L, 2L, 2L, 2L }));
        One("p010", false, () => Solution.@remove_duplicates(new long[] { 1L, 1L, 1L, 1L }));
        One("p011", false, () => Solution.@remove_duplicates(new long[] { 1L, 1L, 1L, 1L, 1L }));
        One("p012", false, () => Solution.@remove_duplicates(new long[] { 2L, 2L, 2L, 2L, 2L }));
        One("p013", false, () => Solution.@remove_duplicates(new long[] { 2L, 1L, 2L, 1L, 1L }));
        One("p014", false, () => Solution.@remove_duplicates(new long[] { 2L, 1L, 1L, 1L, 1L }));
        One("p015", false, () => Solution.@remove_duplicates(new long[] { 20L, 10L, 10L }));
        One("p016", false, () => Solution.@remove_duplicates(new long[] { 1L, 1L, 1L, 1L, 1L, 1L }));
        One("p017", false, () => Solution.@remove_duplicates(new long[] { 2L, 1L, 2L, 1L, 1L, 1L }));
        One("p018", false, () => Solution.@remove_duplicates(new long[] { 0L, 0L, 0L, 0L, 0L, 0L }));
        One("p019", false, () => Solution.@remove_duplicates(new long[] { 2L, 1L, 2L, 3L, 1L, 1L }));
        One("p020", false, () => Solution.@remove_duplicates(new long[] { -1L, 0L, 0L, -1L, 1L }));
        One("p021", false, () => Solution.@remove_duplicates(new long[] { 7L, 10L, 6L }));
        One("p022", false, () => Solution.@remove_duplicates(new long[] { -1L, 0L, 1L, 0L, -1L, 1L }));
        One("p023", false, () => Solution.@remove_duplicates(new long[] { 2L, 1L, 2L, 2L, 1L, 1L, 1L }));
        One("p024", false, () => Solution.@remove_duplicates(new long[] { 1L, -1L, 0L, 1L, -1L, 0L }));
        One("p025", false, () => Solution.@remove_duplicates(new long[] { 10L, 11L, 10L, 10L }));
        One("p026", false, () => Solution.@remove_duplicates(new long[] { 2L, 2L, 2L, 2L, 2L, 2L, 2L }));
    }
}
