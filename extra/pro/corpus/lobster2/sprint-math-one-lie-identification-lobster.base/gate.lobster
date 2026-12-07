// canary: sprint-corpus-906f8cab-54b7-4e63-92f4-ba45c28967aa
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
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x2d\x6d\x61\x6a\x6f\x72\x69\x74\x79\x20" + card_enc1(solve_certify_identification(2, 3, [2], [1]))
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x2d\x74\x77\x6f\x2d\x72\x65\x70\x6f\x72\x74\x73\x20" + card_enc1(solve_certify_identification(2, 2, [2], [1]))
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x2d\x64\x69\x73\x61\x62\x6c\x65\x64\x20" + card_enc1(solve_certify_identification(3, 0, [2, 4], [0, 3]))
card_run()
