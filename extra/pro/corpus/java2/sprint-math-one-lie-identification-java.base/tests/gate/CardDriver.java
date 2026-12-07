// canary: sprint-corpus-463d92d1-0b0d-4977-9d16-c29408236803
import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;

final class CardDriver {
    interface Reader<T> { T get() throws IOException; }

    record Input(DataInputStream data) {
        String text() throws IOException {
            int n = data.readInt();
            StringBuilder s = new StringBuilder(n);
            for (int i = 0; i < n; i++) s.append(data.readChar());
            return s.toString();
        }
        <T> List<T> list(Reader<T> reader) throws IOException {
            int n = data.readInt();
            var values = new ArrayList<T>(n);
            for (int i = 0; i < n; i++) values.add(reader.get());
            return values;
        }
        <T> Set<T> set(Reader<T> reader) throws IOException {
            return new LinkedHashSet<>(list(reader));
        }
        <T> Map<String,T> map(Reader<T> reader) throws IOException {
            int n = data.readInt();
            var values = new LinkedHashMap<String,T>();
            for (int i = 0; i < n; i++) values.put(text(), reader.get());
            return values;
        }
        <T> Optional<T> optional(Reader<T> reader) throws IOException {
            return data.readBoolean() ? Optional.of(reader.get()) : Optional.empty();
        }
        void end() throws IOException {
            if (data.read() != -1) throw new IOException("trailing argument data");
        }
    }

    static String quote(String s) {
        StringBuilder out = new StringBuilder("\"");
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (c == '"' || c == '\\') out.append('\\').append(c);
            else if (c < 32 || c > 126) {
                out.append("\\u");
                for (int shift = 12; shift >= 0; shift -= 4)
                    out.append(Character.forDigit((c >> shift) & 15, 16));
            } else out.append(c);
        }
        return out.append('"').toString();
    }

    record Shape(Class<?> kind, Shape... children) {}

    static String json(Shape shape, Object value) {
        if (!shape.kind().isInstance(value))
            throw new IllegalStateException("return value outside declared type " + shape.kind().getSimpleName());
        if (value instanceof Long || value instanceof Boolean) return value.toString();
        if (value instanceof Double x && Double.isFinite(x)) return x.toString();
        if (value instanceof String s) return quote(s);
        Shape[] children = shape.children();
        if (value instanceof Optional<?> v) return v.isEmpty() ? "null" : json(children[0], v.get());
        if (CardTuple.class.isAssignableFrom(shape.kind())) {
            Object[] elements = ((CardTuple) value).elements();
            var out = new StringJoiner(",", "[", "]");
            for (int i = 0; i < children.length; i++) out.add(json(children[i], elements[i]));
            return out.toString();
        }
        if (shape.kind() == List.class || shape.kind() == Set.class) {
            var values = (Collection<?>) value;
            var out = new StringJoiner(",", "[", "]");
            for (Object item : values) out.add(json(children[0], item));
            return out.toString();
        }
        if (value instanceof Map<?,?> values) {
            var out = new StringJoiner(",", "{", "}");
            for (var entry : values.entrySet()) {
                if (!(entry.getKey() instanceof String key))
                    throw new IllegalStateException("map key must be a String");
                out.add(quote(key) + ":" + json(children[0], entry.getValue()));
            }
            return out.toString();
        }
        throw new IllegalStateException("invalid function return value");
    }

    static String reply(Shape shape, Object value) { return "{\"v\":" + json(shape, value) + "}"; }

    static String call(String name, Input in) throws IOException {
        return switch (name) {
            case "certify_identification" -> {
                long a0 = in.data.readLong();
                long a1 = in.data.readLong();
                List<Long> a2 = in.list(() -> in.data.readLong());
                List<Long> a3 = in.list(() -> in.data.readLong());
                in.end();
                yield reply(new Shape(List.class, new Shape(Long.class)), Solution.solve_certify_identification(a0, a1, a2, a3));
            }
            default -> throw new IOException("unknown function");
        };
    }

    public static void main(String[] args) throws IOException {
        PrintStream results = System.out;
        System.setOut(System.err);
        try (var input = Files.newBufferedReader(Path.of(args[0]), StandardCharsets.UTF_8)) {
            input.readLine(); // generated canary header
            for (String line; (line = input.readLine()) != null;) {
                String[] fields = line.split("\\t", -1);
                byte[] bytes = Base64.getDecoder().decode(fields[2]);
                Input in = new Input(new DataInputStream(new ByteArrayInputStream(bytes)));
                String result;
                try { result = call(fields[1], in); }
                catch (RuntimeException | AssertionError error) {
                    result = "{\"x\":" + quote(error.getClass().getName()) + "}";
                }
                results.println("@@case " + fields[0] + " " + result);
            }
        }
    }
}
