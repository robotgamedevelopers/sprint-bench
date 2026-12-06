// canary: sprint-corpus-1aaf17e6-7b7d-4923-9c3a-54e0ddfba2b3
using System.Collections;
using System.Runtime.CompilerServices;
using System.Text.Json;

internal static class CardDriver
{
    private sealed record Shape(Type NativeType, string Kind, params Shape[] Members)
    {
        public static Shape Of<T>(string kind, params Shape[] members) => new(typeof(T), kind, members);
    }

    private static readonly Shape Return0 = Shape.Of<long>("int");

    private static object? JsonValue(Shape shape, object? value, bool canonical = false)
    {
        if (shape.Kind == "optional")
            return value is null ? null : JsonValue(shape.Members[0], value, canonical);
        if (value is null || value.GetType() != shape.NativeType)
            throw new InvalidCastException("value outside declared return type");

        switch (shape.Kind)
        {
            case "tuple":
                var tuple = (ITuple)value;
                if (tuple.Length != shape.Members.Length)
                    throw new InvalidCastException("incorrect tuple arity");
                return Enumerable.Range(0, tuple.Length)
                    .Select(i => JsonValue(shape.Members[i], tuple[i], canonical)).ToArray();
            case "map":
                var map = new SortedDictionary<string, object?>(StringComparer.Ordinal);
                foreach (DictionaryEntry entry in (IDictionary)value)
                    map.Add((string)entry.Key, JsonValue(shape.Members[0], entry.Value, canonical));
                return map;
            case "list":
                return ((Array)value).Cast<object?>()
                    .Select(item => JsonValue(shape.Members[0], item, canonical)).ToArray();
            case "set":
                // Keep the result order for hashes and delegated checkers. For uniqueness,
                // canonicalize nested sets, maps and signed zero before comparing members.
                var result = new List<object?>();
                var seen = new SortedDictionary<string, object?>(StringComparer.Ordinal);
                foreach (object? item in (Array)value)
                {
                    var keyValue = JsonValue(shape.Members[0], item, true);
                    if (!seen.TryAdd(JsonSerializer.Serialize(keyValue), keyValue))
                        throw new InvalidCastException("duplicate set member");
                    if (!canonical)
                        result.Add(JsonValue(shape.Members[0], item));
                }
                return canonical ? seen.Values.ToArray() : result.ToArray();
            case "float":
                double number = (double)value;
                if (!double.IsFinite(number))
                    throw new InvalidCastException("non-finite float");
                return canonical && number == 0 ? 0d : number;
            default:
                return value;
        }
    }

    private static string Call(Shape shape, Func<object?> call, bool acceptsError)
    {
        object? value;
        try { value = call(); }
        catch (ArgumentException) when (acceptsError) { return JsonSerializer.Serialize(new { e = 1 }); }
        catch (Exception e) { return JsonSerializer.Serialize(new { x = e.GetType().Name }); }
        try { return JsonSerializer.Serialize(new { v = JsonValue(shape, value) }); }
        catch (Exception e) { return JsonSerializer.Serialize(new { x = e.GetType().Name }); }
    }

    private static void Main()
    {
        var output = Console.Out;
        Console.SetOut(Console.Error);
        void One(string id, Shape shape, bool acceptsError, Func<object?> call) =>
            output.WriteLine("@@case " + id + " " + Call(shape, call, acceptsError));
        One("p001", Return0, true, () => Solution.@distance("", ""));
        One("p002", Return0, true, () => Solution.@distance("A", "A"));
        One("p003", Return0, true, () => Solution.@distance("G", "T"));
        One("p004", Return0, true, () => Solution.@distance("GGACTGAAATCTG", "GGACTGAAATCTG"));
        One("p005", Return0, true, () => Solution.@distance("GGACGGATTCTG", "AGGACGGATTCT"));
        One("p006", Return0, true, () => Solution.@distance("AATG", "AAA"));
        One("p007", Return0, true, () => Solution.@distance("ATA", "AGTG"));
        One("p008", Return0, true, () => Solution.@distance("", "G"));
        One("p009", Return0, true, () => Solution.@distance("G", ""));
    }
}
