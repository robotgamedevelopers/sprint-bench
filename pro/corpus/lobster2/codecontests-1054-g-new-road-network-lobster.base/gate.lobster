// canary: sprint-corpus-add51c61-52d5-4429-9573-0208bdce2b73
import "solution.lobster"
def card_hex(s: string) -> string:
    var out = ""
    for (s.length) i:
        out += number_to_string(read_uint8_le(s, i), 16, 2)
    return out
def card_enc0(v: string) -> string:
    return "\x7b\x22\x73\x22\x3a\x22" + card_hex(v) + "\x22\x7d"
def card_enc1(v: [string]) -> string:
    var s = "["
    for (v) x, j:
        if j: s += ","
        s += card_enc0(x)
    return s + "]"
def card_enc2(v: int) -> string:
    return "" + v
def card_enc3(v: [int]) -> string:
    var s = "["
    for (v) x, j:
        if j: s += ","
        s += card_enc2(x)
    return s + "]"
def card_run():
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x75\x62\x2d\x30\x20" + card_enc3(solve_road_network(["\x30\x30\x31\x31", "\x31\x31\x31\x30", "\x30\x31\x31\x31"]))
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x75\x62\x2d\x31\x20" + card_enc3(solve_road_network(["\x30\x31\x31", "\x31\x30\x31", "\x31\x31\x30"]))
card_run()
