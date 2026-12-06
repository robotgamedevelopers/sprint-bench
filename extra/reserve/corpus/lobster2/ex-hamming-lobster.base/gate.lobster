// canary: sprint-corpus-ee9d76d8-a75b-40a0-9658-ca436d744af8
import "solution.lobster"
def card_hex(s: string) -> string:
    var out = ""
    for (s.length) i:
        out += number_to_string(read_uint8_le(s, i), 16, 2)
    return out
def card_enc0(v: string) -> string:
    return "\x7b\x22\x73\x22\x3a\x22" + card_hex(v) + "\x22\x7d"
def card_enc1(v: int) -> string:
    return "" + v
def card_run():
    let ok0, v0 = solve_distance("", "")
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x30\x31\x20" + (if ok0: card_enc1(v0) else: "error")
    let ok1, v1 = solve_distance("\x41", "\x41")
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x30\x32\x20" + (if ok1: card_enc1(v1) else: "error")
    let ok2, v2 = solve_distance("\x47", "\x54")
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x30\x33\x20" + (if ok2: card_enc1(v2) else: "error")
    let ok3, v3 = solve_distance("\x47\x47\x41\x43\x54\x47\x41\x41\x41\x54\x43\x54\x47", "\x47\x47\x41\x43\x54\x47\x41\x41\x41\x54\x43\x54\x47")
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x30\x34\x20" + (if ok3: card_enc1(v3) else: "error")
    let ok4, v4 = solve_distance("\x47\x47\x41\x43\x47\x47\x41\x54\x54\x43\x54\x47", "\x41\x47\x47\x41\x43\x47\x47\x41\x54\x54\x43\x54")
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x30\x35\x20" + (if ok4: card_enc1(v4) else: "error")
    let ok5, v5 = solve_distance("\x41\x41\x54\x47", "\x41\x41\x41")
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x30\x36\x20" + (if ok5: card_enc1(v5) else: "error")
    let ok6, v6 = solve_distance("\x41\x54\x41", "\x41\x47\x54\x47")
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x30\x37\x20" + (if ok6: card_enc1(v6) else: "error")
    let ok7, v7 = solve_distance("", "\x47")
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x30\x38\x20" + (if ok7: card_enc1(v7) else: "error")
    let ok8, v8 = solve_distance("\x47", "")
    print "\x40\x6c\x6f\x62\x73\x74\x65\x72\x20\x70\x30\x30\x39\x20" + (if ok8: card_enc1(v8) else: "error")
card_run()
