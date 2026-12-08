// canary: sprint-corpus-ce8a3ece-c5ad-4fc5-9503-5658b620d09e
// Each child calls one function. The parent emits the raw result for tests/check.py.
#[path = "../solution.rs"]
mod solution;

use std::fmt::Write as _;
use std::io::{self, Write as _};
use std::os::fd::{AsFd, AsRawFd};
use std::process::{Command, Stdio};

fn quote(s: &str) -> String {
    let mut out = String::from("\"");
    for c in s.chars() {
        match c {
            '"' => out.push_str("\\\""),
            '\\' => out.push_str("\\\\"),
            '\u{0}'..='\u{1f}' => write!(out, "\\u{:04x}", c as u32).unwrap(),
            _ => out.push(c),
        }
    }
    out.push('"');
    out
}

fn encode_0(v: &bool) -> String { v.to_string() }

fn call(index: usize) -> String {
    match index {
        0 => { let v: bool = solution::prime_length(String::from("Hello")); format!("{{\"v\":{}}}", encode_0(&v)) },
        1 => { let v: bool = solution::prime_length(String::from("abcdcba")); format!("{{\"v\":{}}}", encode_0(&v)) },
        2 => { let v: bool = solution::prime_length(String::from("kittens")); format!("{{\"v\":{}}}", encode_0(&v)) },
        3 => { let v: bool = solution::prime_length(String::from("orange")); format!("{{\"v\":{}}}", encode_0(&v)) },
        4 => { let v: bool = solution::prime_length(String::from("wow")); format!("{{\"v\":{}}}", encode_0(&v)) },
        5 => { let v: bool = solution::prime_length(String::from("world")); format!("{{\"v\":{}}}", encode_0(&v)) },
        6 => { let v: bool = solution::prime_length(String::from("MadaM")); format!("{{\"v\":{}}}", encode_0(&v)) },
        7 => { let v: bool = solution::prime_length(String::from("Wow")); format!("{{\"v\":{}}}", encode_0(&v)) },
        8 => { let v: bool = solution::prime_length(String::from("")); format!("{{\"v\":{}}}", encode_0(&v)) },
        9 => { let v: bool = solution::prime_length(String::from("HI")); format!("{{\"v\":{}}}", encode_0(&v)) },
        10 => { let v: bool = solution::prime_length(String::from("go")); format!("{{\"v\":{}}}", encode_0(&v)) },
        11 => { let v: bool = solution::prime_length(String::from("gogo")); format!("{{\"v\":{}}}", encode_0(&v)) },
        12 => { let v: bool = solution::prime_length(String::from("aaaaaaaaaaaaaaa")); format!("{{\"v\":{}}}", encode_0(&v)) },
        13 => { let v: bool = solution::prime_length(String::from("Madam")); format!("{{\"v\":{}}}", encode_0(&v)) },
        14 => { let v: bool = solution::prime_length(String::from("M")); format!("{{\"v\":{}}}", encode_0(&v)) },
        15 => { let v: bool = solution::prime_length(String::from("0")); format!("{{\"v\":{}}}", encode_0(&v)) },
        16 => { let v: bool = solution::prime_length(String::from("a")); format!("{{\"v\":{}}}", encode_0(&v)) },
        17 => { let v: bool = solution::prime_length(String::from("ab")); format!("{{\"v\":{}}}", encode_0(&v)) },
        18 => { let v: bool = solution::prime_length(String::from("Z")); format!("{{\"v\":{}}}", encode_0(&v)) },
        19 => { let v: bool = solution::prime_length(String::from("pZ")); format!("{{\"v\":{}}}", encode_0(&v)) },
        20 => { let v: bool = solution::prime_length(String::from("aa")); format!("{{\"v\":{}}}", encode_0(&v)) },
        21 => { let v: bool = solution::prime_length(String::from("p")); format!("{{\"v\":{}}}", encode_0(&v)) },
        22 => { let v: bool = solution::prime_length(String::from("x")); format!("{{\"v\":{}}}", encode_0(&v)) },
        23 => { let v: bool = solution::prime_length(String::from("dD")); format!("{{\"v\":{}}}", encode_0(&v)) },
        24 => { let v: bool = solution::prime_length(String::from("ss")); format!("{{\"v\":{}}}", encode_0(&v)) },
        25 => { let v: bool = solution::prime_length(String::from("he")); format!("{{\"v\":{}}}", encode_0(&v)) },
        26 => { let v: bool = solution::prime_length(String::from("C")); format!("{{\"v\":{}}}", encode_0(&v)) },
        27 => { let v: bool = solution::prime_length(String::from("W")); format!("{{\"v\":{}}}", encode_0(&v)) },
        28 => { let v: bool = solution::prime_length(String::from("is")); format!("{{\"v\":{}}}", encode_0(&v)) },
        29 => { let v: bool = solution::prime_length(String::from("qu")); format!("{{\"v\":{}}}", encode_0(&v)) },
        30 => { let v: bool = solution::prime_length(String::from("cO")); format!("{{\"v\":{}}}", encode_0(&v)) },
        31 => { let v: bool = solution::prime_length(String::from("b")); format!("{{\"v\":{}}}", encode_0(&v)) },
        32 => { let v: bool = solution::prime_length(String::from("eD")); format!("{{\"v\":{}}}", encode_0(&v)) },
        33 => { let v: bool = solution::prime_length(String::from(" ")); format!("{{\"v\":{}}}", encode_0(&v)) },
        34 => { let v: bool = solution::prime_length(String::from("A")); format!("{{\"v\":{}}}", encode_0(&v)) },
        35 => { let v: bool = solution::prime_length(String::from("g")); format!("{{\"v\":{}}}", encode_0(&v)) },
        36 => { let v: bool = solution::prime_length(String::from("y")); format!("{{\"v\":{}}}", encode_0(&v)) },
        37 => { let v: bool = solution::prime_length(String::from("ma")); format!("{{\"v\":{}}}", encode_0(&v)) },
        38 => { let v: bool = solution::prime_length(String::from("i")); format!("{{\"v\":{}}}", encode_0(&v)) },
        39 => { let v: bool = solution::prime_length(String::from("ii")); format!("{{\"v\":{}}}", encode_0(&v)) },
        _ => unreachable!(),
    }
}

const IDS: &[&str] = &["p000", "p001", "p002", "p003", "p004", "p005", "p006", "p007", "p008", "p009", "p010", "p011", "p012", "p013", "p014", "p015", "p016", "p017", "p018", "p019", "p020", "p021", "p022", "p023", "p024", "p025", "p026", "p027", "p028", "p029", "p030", "p031", "p032", "p033", "p034", "p035", "p036", "p037", "p038", "p039"];

// The Linux checker may terminate a driver at its time limit. Tie a case child's lifetime
// to that driver, including the race where the parent has already exited during startup.
fn bind_parent(parent: u32) -> io::Result<()> {
    unsafe extern "C" {
        fn prctl(option: i32, ...) -> i32;
        fn getppid() -> i32;
    }
    const PR_SET_PDEATHSIG: i32 = 1;
    const SIGKILL: std::os::raw::c_ulong = 9;
    if unsafe { prctl(PR_SET_PDEATHSIG, SIGKILL, 0usize, 0usize, 0usize) } != 0 {
        return Err(io::Error::last_os_error());
    }
    if unsafe { getppid() } as u32 != parent {
        return Err(io::Error::other("case driver exited"));
    }
    Ok(())
}

fn main() -> io::Result<()> {
    let mut args = std::env::args().skip(1);
    if let Some(arg) = args.next() {
        bind_parent(args.next().unwrap().parse().unwrap())?;
        let mut result = std::fs::File::from(io::stdout().as_fd().try_clone_to_owned()?);
        // Keep candidate prints off the result pipe. dup2 preserves stderr and atomically
        // redirects fd 1. The duplicated file above remains the child's result channel.
        unsafe extern "C" { fn dup2(from: i32, to: i32) -> i32; }
        if unsafe { dup2(io::stderr().as_raw_fd(), io::stdout().as_raw_fd()) } < 0 {
            return Err(io::Error::last_os_error());
        }
        let raw = call(arg.parse().unwrap());
        return result.write_all(raw.as_bytes());
    }
    let executable = std::env::current_exe()?;
    for (index, id) in IDS.iter().enumerate() {
        let child = Command::new(&executable).arg(index.to_string()).arg(std::process::id().to_string())
            .stderr(Stdio::inherit()).output()?;
        let raw = if child.status.success() && !child.stdout.is_empty() {
            String::from_utf8(child.stdout).expect("encoded result is UTF-8")
        } else {
            format!("{{\"x\":{}}}", quote(&format!("child exited {}", child.status)))
        };
        println!("@@case {id} {raw}");
    }
    Ok(())
}
