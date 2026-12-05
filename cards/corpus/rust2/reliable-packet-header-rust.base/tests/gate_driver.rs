// canary: sprint-corpus-e0d56050-7949-4c61-97b3-6f8bc935f2f9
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

fn encode_1(v: &i64) -> String { v.to_string() }
fn encode_0(v: &Vec<i64>) -> String { format!("[{}]", v.iter().map(encode_1).collect::<Vec<_>>().join(",")) }

fn call(index: usize) -> String {
    match index {
        0 => { let v: Vec<i64> = solution::packet_header(0_i64, 0_i64, 4294967295_i64); format!("{{\"v\":{}}}", encode_0(&v)) },
        1 => { let v: Vec<i64> = solution::packet_header(255_i64, 0_i64, 0_i64); format!("{{\"v\":{}}}", encode_0(&v)) },
        2 => { let v: Vec<i64> = solution::packet_header(256_i64, 0_i64, 4278255360_i64); format!("{{\"v\":{}}}", encode_0(&v)) },
        3 => { let v: Vec<i64> = solution::packet_header(7_i64, 65535_i64, 3735928559_i64); format!("{{\"v\":{}}}", encode_0(&v)) },
        4 => { let v: Vec<i64> = solution::packet_header(65535_i64, 255_i64, 4294967040_i64); format!("{{\"v\":{}}}", encode_0(&v)) },
        5 => { let v: Vec<i64> = solution::packet_header(32768_i64, 32760_i64, 16777215_i64); format!("{{\"v\":{}}}", encode_0(&v)) },
        6 => { let v: Vec<i64> = solution::packet_header(1_i64, 254_i64, 255_i64); format!("{{\"v\":{}}}", encode_0(&v)) },
        7 => { let v: Vec<i64> = solution::packet_header(1000_i64, 999_i64, 4294902015_i64); format!("{{\"v\":{}}}", encode_0(&v)) },
        _ => unreachable!(),
    }
}

const IDS: &[&str] = &["p000", "p001", "p002", "p003", "p004", "p005", "p006", "p007"];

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
