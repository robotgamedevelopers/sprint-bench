// canary: sprint-corpus-40b4b8b5-8048-4b35-9190-cd73a1f762af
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

fn encode_0(v: &String) -> String { quote(v) }

fn call(index: usize) -> String {
    match index {
        0 => { let v: String = solution::find_max(vec![String::from("name"), String::from("of"), String::from("string")]); format!("{{\"v\":{}}}", encode_0(&v)) },
        1 => { let v: String = solution::find_max(vec![String::from("name"), String::from("enam"), String::from("game")]); format!("{{\"v\":{}}}", encode_0(&v)) },
        2 => { let v: String = solution::find_max(vec![String::from("aaaaaaa"), String::from("bb"), String::from("cc")]); format!("{{\"v\":{}}}", encode_0(&v)) },
        3 => { let v: String = solution::find_max(vec![String::from("abc"), String::from("cba")]); format!("{{\"v\":{}}}", encode_0(&v)) },
        4 => { let v: String = solution::find_max(vec![String::from("play"), String::from("this"), String::from("game"), String::from("of"), String::from("footbott")]); format!("{{\"v\":{}}}", encode_0(&v)) },
        5 => { let v: String = solution::find_max(vec![String::from("we"), String::from("are"), String::from("gonna"), String::from("rock")]); format!("{{\"v\":{}}}", encode_0(&v)) },
        6 => { let v: String = solution::find_max(vec![String::from("we"), String::from("are"), String::from("a"), String::from("mad"), String::from("nation")]); format!("{{\"v\":{}}}", encode_0(&v)) },
        7 => { let v: String = solution::find_max(vec![String::from("this"), String::from("is"), String::from("a"), String::from("prrk")]); format!("{{\"v\":{}}}", encode_0(&v)) },
        8 => { let v: String = solution::find_max(vec![String::from("b")]); format!("{{\"v\":{}}}", encode_0(&v)) },
        9 => { let v: String = solution::find_max(vec![String::from("play"), String::from("play"), String::from("play")]); format!("{{\"v\":{}}}", encode_0(&v)) },
        10 => { let v: String = solution::find_max(vec![String::from("")]); format!("{{\"v\":{}}}", encode_0(&v)) },
        11 => { let v: String = solution::find_max(vec![String::from("f")]); format!("{{\"v\":{}}}", encode_0(&v)) },
        12 => { let v: String = solution::find_max(vec![String::from("q")]); format!("{{\"v\":{}}}", encode_0(&v)) },
        13 => { let v: String = solution::find_max(vec![String::from("c")]); format!("{{\"v\":{}}}", encode_0(&v)) },
        14 => { let v: String = solution::find_max(vec![String::from("c"), String::from("")]); format!("{{\"v\":{}}}", encode_0(&v)) },
        15 => { let v: String = solution::find_max(vec![String::from("llo")]); format!("{{\"v\":{}}}", encode_0(&v)) },
        16 => { let v: String = solution::find_max(vec![String::from("cat")]); format!("{{\"v\":{}}}", encode_0(&v)) },
        17 => { let v: String = solution::find_max(vec![String::from("cba")]); format!("{{\"v\":{}}}", encode_0(&v)) },
        18 => { let v: String = solution::find_max(vec![String::from("kiw")]); format!("{{\"v\":{}}}", encode_0(&v)) },
        19 => { let v: String = solution::find_max(vec![String::from("q"), String::from("q")]); format!("{{\"v\":{}}}", encode_0(&v)) },
        20 => { let v: String = solution::find_max(vec![String::from("ff"), String::from("")]); format!("{{\"v\":{}}}", encode_0(&v)) },
        21 => { let v: String = solution::find_max(vec![String::from("f"), String::from("ff")]); format!("{{\"v\":{}}}", encode_0(&v)) },
        22 => { let v: String = solution::find_max(vec![String::from("defg")]); format!("{{\"v\":{}}}", encode_0(&v)) },
        23 => { let v: String = solution::find_max(vec![String::from("hello")]); format!("{{\"v\":{}}}", encode_0(&v)) },
        24 => { let v: String = solution::find_max(vec![String::from("o"), String::from("xyx")]); format!("{{\"v\":{}}}", encode_0(&v)) },
        25 => { let v: String = solution::find_max(vec![String::from("a"), String::from("b"), String::from("c")]); format!("{{\"v\":{}}}", encode_0(&v)) },
        26 => { let v: String = solution::find_max(vec![String::from("f"), String::from("ff"), String::from("")]); format!("{{\"v\":{}}}", encode_0(&v)) },
        27 => { let v: String = solution::find_max(vec![String::from("cc"), String::from("c"), String::from("")]); format!("{{\"v\":{}}}", encode_0(&v)) },
        28 => { let v: String = solution::find_max(vec![String::from("ff"), String::from(""), String::from("")]); format!("{{\"v\":{}}}", encode_0(&v)) },
        29 => { let v: String = solution::find_max(vec![String::from("qr"), String::from("pqr")]); format!("{{\"v\":{}}}", encode_0(&v)) },
        30 => { let v: String = solution::find_max(vec![String::from("xyz"), String::from("pqr")]); format!("{{\"v\":{}}}", encode_0(&v)) },
        31 => { let v: String = solution::find_max(vec![String::from("xyx"), String::from("wyx")]); format!("{{\"v\":{}}}", encode_0(&v)) },
        32 => { let v: String = solution::find_max(vec![String::from("cat"), String::from("act")]); format!("{{\"v\":{}}}", encode_0(&v)) },
        33 => { let v: String = solution::find_max(vec![String::from("tac"), String::from("act")]); format!("{{\"v\":{}}}", encode_0(&v)) },
        _ => unreachable!(),
    }
}

const IDS: &[&str] = &["p000", "p001", "p002", "p003", "p004", "p005", "p006", "p007", "p008", "p009", "p010", "p011", "p012", "p013", "p014", "p015", "p016", "p017", "p018", "p019", "p020", "p021", "p022", "p023", "p024", "p025", "p026", "p027", "p028", "p029", "p030", "p031", "p032", "p033"];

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
