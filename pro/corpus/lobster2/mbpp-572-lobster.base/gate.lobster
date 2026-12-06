// canary: sprint-corpus-b6fc5b0b-f8d8-4740-9ebc-2eb04bf519b5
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
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x30\x30\x20" + card_enc1(solve_two_unique_nums([1, 2, 3, 2, 3, 4, 5]))
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x30\x31\x20" + card_enc1(solve_two_unique_nums([1, 2, 3, 2, 4, 5]))
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x30\x32\x20" + card_enc1(solve_two_unique_nums([1, 2, 3, 4, 5]))
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x30\x33\x20" + card_enc1(solve_two_unique_nums([]))
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x30\x34\x20" + card_enc1(solve_two_unique_nums([1]))
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x30\x35\x20" + card_enc1(solve_two_unique_nums([4]))
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x30\x36\x20" + card_enc1(solve_two_unique_nums([0]))
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x30\x37\x20" + card_enc1(solve_two_unique_nums([1, 1]))
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x30\x38\x20" + card_enc1(solve_two_unique_nums([1, 0]))
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x30\x39\x20" + card_enc1(solve_two_unique_nums([1, 8]))
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x31\x30\x20" + card_enc1(solve_two_unique_nums([1, 0, 0, 0]))
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x31\x31\x20" + card_enc1(solve_two_unique_nums([0, 1, 8, 1]))
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x31\x32\x20" + card_enc1(solve_two_unique_nums([1, 9, 8]))
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x31\x33\x20" + card_enc1(solve_two_unique_nums([0, 8, 2]))
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x31\x34\x20" + card_enc1(solve_two_unique_nums([0, 9, 8, 2]))
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x31\x35\x20" + card_enc1(solve_two_unique_nums([1, 1, 2, 3, 3, 4, 4, 5, 5]))
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x31\x36\x20" + card_enc1(solve_two_unique_nums([1, 1, 2, 3, 3, 4, 5, 5]))
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x31\x37\x20" + card_enc1(solve_two_unique_nums([1, 1, 2, 2, 3, 3, 4, 4, 5, 5]))
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x31\x38\x20" + card_enc1(solve_two_unique_nums([1, 1, 2, 3, 3, 4, 4, 5, 5, 4]))
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x31\x39\x20" + card_enc1(solve_two_unique_nums([1, 1, 2, 3, 3, 4, 4, 5, 5, 5]))
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x32\x30\x20" + card_enc1(solve_two_unique_nums([1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 5]))
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x32\x31\x20" + card_enc1(solve_two_unique_nums([1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 3]))
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x32\x32\x20" + card_enc1(solve_two_unique_nums([1, 1, 2, 3, 3, 4, 4, 5, 4, 4]))
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x32\x33\x20" + card_enc1(solve_two_unique_nums([1, 7, 1, 2, 3, 3, 4, 4, 5, 4, 4]))
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x32\x34\x20" + card_enc1(solve_two_unique_nums([1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8]))
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x32\x35\x20" + card_enc1(solve_two_unique_nums([1, 1, 8, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8]))
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x32\x36\x20" + card_enc1(solve_two_unique_nums([1, 2, 3, 2, 4, 5, 3, 6, 4, 7, 8, 9, 5, 6]))
card_run()
