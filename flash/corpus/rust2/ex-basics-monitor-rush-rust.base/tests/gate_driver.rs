// canary: sprint-corpus-b20284a5-b4e3-4c3c-95b5-116019c64d8d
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
        0 => { let v: Vec<i64> = solution::allocate_cubicles(vec![65_i64, 1_i64, 56_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        1 => { let v: Vec<i64> = solution::allocate_cubicles(vec![5_i64, 6_i64, 18_i64, 56_i64, 18_i64, 8_i64, 1_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        2 => { let v: Vec<i64> = solution::allocate_cubicles(vec![]); format!("{{\"v\":{}}}", encode_0(&v)) },
        3 => { let v: Vec<i64> = solution::allocate_cubicles(vec![5_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        4 => { let v: Vec<i64> = solution::allocate_cubicles(vec![3_i64, 3_i64, 3_i64, 3_i64, 3_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        5 => { let v: Vec<i64> = solution::allocate_cubicles(vec![3_i64, 1_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        6 => { let v: Vec<i64> = solution::allocate_cubicles(vec![5_i64, 5_i64, 6_i64, 18_i64, 56_i64, 18_i64, 8_i64, 1_i64, 1_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        7 => { let v: Vec<i64> = solution::allocate_cubicles(vec![5_i64, 6_i64, 18_i64, 56_i64, 18_i64, 8_i64, 1_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        8 => { let v: Vec<i64> = solution::allocate_cubicles(vec![52_i64, 7_i64, 26_i64, 29_i64, 54_i64, 17_i64, 22_i64, 29_i64, 29_i64, 36_i64, 2_i64, 31_i64, 44_i64, 25_i64, 47_i64, 30_i64, 44_i64, 47_i64, 59_i64, 30_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        9 => { let v: Vec<i64> = solution::allocate_cubicles(vec![38_i64, 21_i64, 19_i64, 2_i64, 25_i64, 62_i64, 40_i64, 50_i64, 12_i64, 8_i64, 33_i64, 47_i64, 5_i64, 37_i64, 59_i64, 30_i64, 60_i64, 4_i64, 35_i64, 63_i64, 7_i64, 53_i64, 13_i64, 24_i64, 16_i64, 6_i64, 10_i64, 11_i64, 20_i64, 18_i64, 43_i64, 46_i64, 32_i64, 9_i64, 26_i64, 36_i64, 28_i64, 44_i64, 65_i64, 45_i64, 56_i64, 15_i64, 58_i64, 49_i64, 51_i64, 3_i64, 22_i64, 39_i64, 31_i64, 52_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        10 => { let v: Vec<i64> = solution::allocate_cubicles(vec![5_i64, 17_i64, 23_i64, 3_i64, 18_i64, 43_i64, 59_i64, 62_i64, 13_i64, 48_i64, 54_i64, 40_i64, 21_i64, 18_i64, 2_i64, 7_i64, 21_i64, 35_i64, 13_i64, 27_i64, 42_i64, 21_i64, 38_i64, 13_i64, 60_i64, 13_i64, 65_i64, 52_i64, 38_i64, 14_i64, 59_i64, 63_i64, 51_i64, 4_i64, 31_i64, 13_i64, 19_i64, 42_i64, 27_i64, 65_i64, 1_i64, 34_i64, 32_i64, 46_i64, 13_i64, 4_i64, 29_i64, 46_i64, 11_i64, 56_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        11 => { let v: Vec<i64> = solution::allocate_cubicles(vec![21_i64, 12_i64, 54_i64, 50_i64, 51_i64, 4_i64, 9_i64, 7_i64, 4_i64, 11_i64, 33_i64, 35_i64, 42_i64, 56_i64, 4_i64, 43_i64, 42_i64, 33_i64, 64_i64, 55_i64, 55_i64, 3_i64, 5_i64, 8_i64, 53_i64, 44_i64, 3_i64, 2_i64, 49_i64, 1_i64, 23_i64, 65_i64, 29_i64, 33_i64, 47_i64, 57_i64, 65_i64, 57_i64, 22_i64, 48_i64, 30_i64, 42_i64, 64_i64, 55_i64, 3_i64, 14_i64, 55_i64, 41_i64, 60_i64, 45_i64, 56_i64, 58_i64, 13_i64, 33_i64, 39_i64, 1_i64, 42_i64, 40_i64, 44_i64, 36_i64, 28_i64, 47_i64, 6_i64, 52_i64, 65_i64, 8_i64, 17_i64, 47_i64, 54_i64, 54_i64, 4_i64, 24_i64, 41_i64, 1_i64, 23_i64, 37_i64, 65_i64, 13_i64, 30_i64, 26_i64, 48_i64, 29_i64, 28_i64, 34_i64, 55_i64, 62_i64, 58_i64, 52_i64, 28_i64, 12_i64, 15_i64, 10_i64, 45_i64, 29_i64, 19_i64, 46_i64, 11_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        _ => unreachable!(),
    }
}

const IDS: &[&str] = &["p001", "p002", "p003", "p004", "p005", "p006", "p007", "p008", "p009", "p010", "p011", "p012"];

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
