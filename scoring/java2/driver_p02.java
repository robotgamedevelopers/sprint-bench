package schema;

// Referee driver for java2 p02-int-bits. Built as Driver.java beside the
// candidate's slot_p02-int-bits.java; the referee passes the request as a token line:
//   decode WIDTHS HEX          -> "ok V1 ... Vn" | "refuse past_end|nonzero_padding|trailing_data|value_out_of_range"
//   encode WIDTHS V1,...,Vn    -> "ok BITS HEX"  | "refuse value_out_of_range"
// Every width the request names reaches P02 (0 and 65 included), and so does an
// encode value list whose count differs from the field count. A value is carried
// as the bit pattern of an unsigned 64-bit number, so values from 2^63 to 2^64-1
// reach P02 as negative longs. The driver answers value_out_of_range itself only
// for a value text the long surface cannot carry: one that is not decimal digits
// (empty, a sign, letters; a negative text must not become the same bit pattern
// as a large unsigned value) or one above 2^64-1. Leading zeros are the same number.
// Candidate results: a code outside 1..7 is "refuse unknown_code", an encode
// whose nout is off the buffer or whose bit count is negative is "refuse bad_result",
// and a thrown exception or error is "raise": each a completed wrong answer.
// A malformed request token exits 1 with no line. Every verdict comes from P02.
public final class Driver {
    public static void main(String[] args) {
        if (args.length != 3) die();
        int[] widths = parseWidths(args[1]);
        if ("decode".equals(args[0])) {
            byte[] in = hex(args[2]);
            if (in == null) die();
            long[] values = new long[widths.length];
            int rc;
            try {
                rc = P02.decode(widths, in, values);
            } catch (Throwable t) {
                say("raise");
                return;
            }
            if (rc != 0) { refuse(rc); return; }
            StringBuilder sb = new StringBuilder("ok");
            for (long v : values) sb.append(' ').append(Long.toUnsignedString(v));
            say(sb.toString());
            return;
        }
        if ("encode".equals(args[0])) {
            String[] parts = args[2].split(",", -1);
            long[] values = new long[parts.length];
            for (int i = 0; i < parts.length; i++) {
                String p = parts[i];
                if (!isDigits(p)) { refuse(2); return; } // not carriable as an unsigned 64-bit value
                int z = 0;
                while (z < p.length() - 1 && p.charAt(z) == '0') z++; // leading zeros: the same number
                try {
                    values[i] = Long.parseUnsignedLong(p.substring(z));
                } catch (NumberFormatException ex) {
                    refuse(2); // above 2^64 - 1
                    return;
                }
            }
            long total = 0;
            for (int w : widths) total += w;
            byte[] out = new byte[(int) Math.max(8, ((total + 63) / 64) * 8)];
            int[] nout = new int[1];
            int[] bits = new int[1];
            int rc;
            try {
                rc = P02.encode(widths, values, out, nout, bits);
            } catch (Throwable t) {
                say("raise");
                return;
            }
            if (rc != 0) { refuse(rc); return; }
            if (nout[0] < 0 || nout[0] > out.length || bits[0] < 0) { say("refuse bad_result"); return; }
            say("ok " + bits[0] + " " + hexOut(out, nout[0]));
            return;
        }
        die();
    }

    private static String token(int rc) {
        switch (rc) {
            case 1: return "past_end";
            case 2: return "value_out_of_range";
            case 3: return "non_finite_float";
            case 4: return "nonzero_padding";
            case 5: return "trailing_data";
            case 6: return "embedded_nul";
            case 7: return "invalid_utf8";
            default: return "unknown_code";
        }
    }

    private static void refuse(int rc) {
        say("refuse " + token(rc));
    }

    private static int[] parseWidths(String s) {
        String[] parts = s.split(",", -1);
        int[] w = new int[parts.length];
        for (int i = 0; i < parts.length; i++) {
            if (!isDigits(parts[i]) || parts[i].length() > 4) die();
            w[i] = Integer.parseInt(parts[i]);
        }
        return w;
    }

    private static boolean isDigits(String s) {
        if (s.isEmpty()) return false;
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (c < '0' || c > '9') return false;
        }
        return true;
    }

    private static void say(String line) {
        System.out.print(line + "\n");
        System.out.flush();
    }

    private static void die() {
        System.exit(1);
    }

    private static byte[] hex(String s) {
        if ("-".equals(s)) return new byte[0];
        if ((s.length() & 1) != 0) return null;
        byte[] out = new byte[s.length() / 2];
        for (int i = 0; i < out.length; i++) {
            int a = Character.digit(s.charAt(2 * i), 16);
            int b = Character.digit(s.charAt(2 * i + 1), 16);
            if (a < 0 || b < 0) return null;
            out[i] = (byte) ((a << 4) | b);
        }
        return out;
    }

    private static String hexOut(byte[] b, int n) {
        if (n == 0) return "-";
        StringBuilder sb = new StringBuilder(2 * n);
        for (int i = 0; i < n; i++) {
            sb.append(Character.forDigit((b[i] >> 4) & 0xf, 16));
            sb.append(Character.forDigit(b[i] & 0xf, 16));
        }
        return sb.toString();
    }
}
