// canary: sprint-corpus-b031945d-feb3-472d-99d6-1300455beea4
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
        var abi_pack_bits = new Func<long[], long[], long[]>(Solution.@pack_bits).Method;
        if (!abi_pack_bits.IsPublic || abi_pack_bits.ReturnType != typeof(long[]) || !abi_pack_bits.GetParameters().Select(p => p.ParameterType).SequenceEqual(new Type[] { typeof(long[]), typeof(long[]) }))
            throw new InvalidOperationException("Signature differs from the declared interface.");
        One("p000", false, () => Solution.@pack_bits(new long[] {  }, new long[] {  }));
        One("p001", false, () => Solution.@pack_bits(new long[] { 1L, 3L }, new long[] { 1L, 6L }));
        One("p002", false, () => Solution.@pack_bits(new long[] { 8L }, new long[] { 255L }));
        One("p003", false, () => Solution.@pack_bits(new long[] { 4L, 5L }, new long[] { 1L, 23L }));
        One("p004", false, () => Solution.@pack_bits(new long[] { 32L, 32L, 2L }, new long[] { 4294967295L, 0L, 3L }));
        One("p005", false, () => Solution.@pack_bits(new long[] { 1L, 1L, 8L, 8L, 10L, 16L, 32L }, new long[] { 0L, 1L, 10L, 255L, 1000L, 50000L, 9999999L }));
    }
}
