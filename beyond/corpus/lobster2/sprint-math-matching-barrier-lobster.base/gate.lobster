// canary: sprint-corpus-4ce55a38-9877-461a-98db-8668ccddbe49
import "solution.lobster"
def card_hex(s: string) -> string:
    var out = ""
    for (s.length) i:
        out += number_to_string(read_uint8_le(s, i), 16, 2)
    return out
def card_enc0(v: int) -> string:
    return "" + v
def card_enc1(v: [int]) -> string:
    var s = "["
    for (v) x, j:
        if j: s += ","
        s += card_enc0(x)
    return s + "]"
def card_run():
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x30\x30\x20" + card_enc1(solve_certify_matching(4, [0, 1, 1, 2, 2, 3]))
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x30\x31\x20" + card_enc1(solve_certify_matching(4, [0, 1, 0, 2, 0, 3]))
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x30\x32\x20" + card_enc1(solve_certify_matching(6, [0, 1, 1, 2, 0, 2, 0, 3, 0, 4, 0, 5]))
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x30\x33\x20" + card_enc1(solve_certify_matching(1, []))
card_run()
