// canary: sprint-corpus-1d774ed4-d7a5-442f-9bf4-0e2b9e656c84
using System.Collections;
using System.Runtime.CompilerServices;
using System.Text.Json;

internal static class CardDriver
{
    private sealed record Shape(Type NativeType, string Kind, params Shape[] Members)
    {
        public static Shape Of<T>(string kind, params Shape[] members) => new(typeof(T), kind, members);
    }

    private static readonly Shape Return0 = Shape.Of<string[]>("list", Shape.Of<string>("string"));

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
        One("p000", Return0, false, () => Solution.@select_words("Mary had a little lamb", 4L));
        One("p001", Return0, false, () => Solution.@select_words("Mary had a little lamb", 3L));
        One("p002", Return0, false, () => Solution.@select_words("simple white space", 2L));
        One("p003", Return0, false, () => Solution.@select_words("Hello world", 4L));
        One("p004", Return0, false, () => Solution.@select_words("Uncle sam", 3L));
        One("p005", Return0, false, () => Solution.@select_words("", 4L));
        One("p006", Return0, false, () => Solution.@select_words("a b c d e f", 1L));
        One("p007", Return0, false, () => Solution.@select_words("", 1L));
        One("p008", Return0, false, () => Solution.@select_words("", 2L));
        One("p009", Return0, false, () => Solution.@select_words("", 5L));
        One("p010", Return0, false, () => Solution.@select_words("", 3L));
        One("p011", Return0, false, () => Solution.@select_words("", 9L));
        One("p012", Return0, false, () => Solution.@select_words("", 0L));
        One("p013", Return0, false, () => Solution.@select_words("", 6L));
        One("p014", Return0, false, () => Solution.@select_words("u", 3L));
        One("p015", Return0, false, () => Solution.@select_words("u", 2L));
        One("p016", Return0, false, () => Solution.@select_words("g", 2L));
        One("p017", Return0, false, () => Solution.@select_words("c", 9L));
        One("p018", Return0, false, () => Solution.@select_words("", 11L));
        One("p019", Return0, false, () => Solution.@select_words("r", 8L));
        One("p020", Return0, false, () => Solution.@select_words("gh", 0L));
        One("p021", Return0, false, () => Solution.@select_words("ab", 4L));
        One("p022", Return0, false, () => Solution.@select_words("ij", 9L));
        One("p023", Return0, false, () => Solution.@select_words("ef", 9L));
        One("p024", Return0, false, () => Solution.@select_words("cd", 7L));
        One("p025", Return0, false, () => Solution.@select_words("uu", 3L));
        One("p026", Return0, false, () => Solution.@select_words("dh", 6L));
        One("p027", Return0, false, () => Solution.@select_words("uu", 5L));
        One("p028", Return0, false, () => Solution.@select_words("ga", 7L));
        One("p029", Return0, false, () => Solution.@select_words("uu", 7L));
        One("p030", Return0, false, () => Solution.@select_words("e", 12L));
    }
}
