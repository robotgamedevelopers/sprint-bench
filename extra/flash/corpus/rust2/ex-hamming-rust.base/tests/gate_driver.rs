// canary: sprint-corpus-b84fa6d6-af97-401f-969c-e4547f03fda4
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

fn encode_0(v: &i64) -> String { v.to_string() }

fn call(index: usize) -> String {
    match index {
        0 => { let v: Result<i64, String> = solution::distance(String::from(""), String::from("")); match v { Ok(v) => format!("{{\"v\":{}}}", encode_0(&v)), Err(_) => "{\"e\":1}".into() } },
        1 => { let v: Result<i64, String> = solution::distance(String::from("A"), String::from("A")); match v { Ok(v) => format!("{{\"v\":{}}}", encode_0(&v)), Err(_) => "{\"e\":1}".into() } },
        2 => { let v: Result<i64, String> = solution::distance(String::from("G"), String::from("T")); match v { Ok(v) => format!("{{\"v\":{}}}", encode_0(&v)), Err(_) => "{\"e\":1}".into() } },
        3 => { let v: Result<i64, String> = solution::distance(String::from("GGACTGAAATCTG"), String::from("GGACTGAAATCTG")); match v { Ok(v) => format!("{{\"v\":{}}}", encode_0(&v)), Err(_) => "{\"e\":1}".into() } },
        4 => { let v: Result<i64, String> = solution::distance(String::from("GGACGGATTCTG"), String::from("AGGACGGATTCT")); match v { Ok(v) => format!("{{\"v\":{}}}", encode_0(&v)), Err(_) => "{\"e\":1}".into() } },
        5 => { let v: Result<i64, String> = solution::distance(String::from("AATG"), String::from("AAA")); match v { Ok(v) => format!("{{\"v\":{}}}", encode_0(&v)), Err(_) => "{\"e\":1}".into() } },
        6 => { let v: Result<i64, String> = solution::distance(String::from("ATA"), String::from("AGTG")); match v { Ok(v) => format!("{{\"v\":{}}}", encode_0(&v)), Err(_) => "{\"e\":1}".into() } },
        7 => { let v: Result<i64, String> = solution::distance(String::from(""), String::from("G")); match v { Ok(v) => format!("{{\"v\":{}}}", encode_0(&v)), Err(_) => "{\"e\":1}".into() } },
        8 => { let v: Result<i64, String> = solution::distance(String::from("G"), String::from("")); match v { Ok(v) => format!("{{\"v\":{}}}", encode_0(&v)), Err(_) => "{\"e\":1}".into() } },
        _ => unreachable!(),
    }
}

const IDS: &[&str] = &["p001", "p002", "p003", "p004", "p005", "p006", "p007", "p008", "p009"];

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
