// canary: sprint-corpus-6dcae8ba-5556-496e-9854-6dd75d84918d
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
        0 => { let v: Vec<i64> = solution::comb_sort(vec![5_i64, 15_i64, 37_i64, 25_i64, 79_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        1 => { let v: Vec<i64> = solution::comb_sort(vec![41_i64, 32_i64, 15_i64, 19_i64, 22_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        2 => { let v: Vec<i64> = solution::comb_sort(vec![99_i64, 15_i64, 13_i64, 47_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        3 => { let v: Vec<i64> = solution::comb_sort(vec![1_i64, 2_i64, 2_i64, 3_i64, 4_i64, 7_i64, 8_i64, 8_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        4 => { let v: Vec<i64> = solution::comb_sort(vec![1_i64, 2_i64, 3_i64, 4_i64, 4_i64, 7_i64, 8_i64, 8_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        5 => { let v: Vec<i64> = solution::comb_sort(vec![1_i64, 2_i64, 3_i64, 4_i64, 7_i64, 8_i64, 8_i64, 77_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        6 => { let v: Vec<i64> = solution::comb_sort(vec![500_i64, 999_i64, 1500_i64, 3000_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        7 => { let v: Vec<i64> = solution::comb_sort(vec![1_i64, 2_i64, 3_i64, 4_i64, 4_i64, 4_i64, 7_i64, 7_i64, 8_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        8 => { let v: Vec<i64> = solution::comb_sort(vec![1_i64, 2_i64, 3_i64, 4_i64, 4_i64, 7_i64, 7_i64, 8_i64, 8_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        9 => { let v: Vec<i64> = solution::comb_sort(vec![1_i64, 2_i64, 3_i64, 4_i64, 5_i64, 6_i64, 7_i64, 8_i64, 9_i64, 10_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        10 => { let v: Vec<i64> = solution::comb_sort(vec![1_i64, 2_i64, 3_i64, 4_i64, 4_i64, 5_i64, 7_i64, 8_i64, 9_i64, 10_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        11 => { let v: Vec<i64> = solution::comb_sort(vec![11_i64, 11_i64, 44_i64, 55_i64, 66_i64, 89_i64, 99_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        12 => { let v: Vec<i64> = solution::comb_sort(vec![1_i64, 2_i64, 3_i64, 4_i64, 5_i64, 6_i64, 6_i64, 7_i64, 9_i64, 9_i64, 10_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        13 => { let v: Vec<i64> = solution::comb_sort(vec![1_i64, 2_i64, 3_i64, 4_i64, 4_i64, 5_i64, 7_i64, 8_i64, 9_i64, 9_i64, 10_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        14 => { let v: Vec<i64> = solution::comb_sort(vec![1_i64, 2_i64, 3_i64, 4_i64, 5_i64, 6_i64, 7_i64, 8_i64, 9_i64, 9_i64, 10_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        15 => { let v: Vec<i64> = solution::comb_sort(vec![1_i64, 2_i64, 3_i64, 4_i64, 4_i64, 5_i64, 6_i64, 7_i64, 8_i64, 9_i64, 10_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        16 => { let v: Vec<i64> = solution::comb_sort(vec![1_i64, 2_i64, 3_i64, 4_i64, 5_i64, 6_i64, 6_i64, 8_i64, 9_i64, 9_i64, 10_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        17 => { let v: Vec<i64> = solution::comb_sort(vec![500_i64, 999_i64, 1500_i64, 1500_i64, 3000_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        18 => { let v: Vec<i64> = solution::comb_sort(vec![500_i64, 1000_i64, 1500_i64, 2000_i64, 3000_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        19 => { let v: Vec<i64> = solution::comb_sort(vec![11_i64, 11_i64, 44_i64, 55_i64, 66_i64, 66_i64, 89_i64, 99_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        20 => { let v: Vec<i64> = solution::comb_sort(vec![1_i64, 2_i64, 3_i64, 4_i64, 4_i64, 5_i64, 7_i64, 8_i64, 9_i64, 10_i64, 100_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        21 => { let v: Vec<i64> = solution::comb_sort(vec![1_i64, 2_i64, 3_i64, 4_i64, 4_i64, 5_i64, 6_i64, 7_i64, 8_i64, 9_i64, 9_i64, 10_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        22 => { let v: Vec<i64> = solution::comb_sort(vec![1_i64, 2_i64, 3_i64, 4_i64, 5_i64, 5_i64, 6_i64, 6_i64, 8_i64, 9_i64, 9_i64, 10_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        23 => { let v: Vec<i64> = solution::comb_sort(vec![1_i64, 2_i64, 3_i64, 4_i64, 5_i64, 6_i64, 7_i64, 7_i64, 8_i64, 9_i64, 9_i64, 10_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        24 => { let v: Vec<i64> = solution::comb_sort(vec![2_i64, 3_i64, 4_i64, 5_i64, 6_i64, 6_i64, 7_i64, 9_i64, 9_i64, 10_i64, 6999_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        25 => { let v: Vec<i64> = solution::comb_sort(vec![8_i64, 11_i64, 22_i64, 33_i64, 44_i64, 66_i64, 77_i64, 88_i64, 99_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        26 => { let v: Vec<i64> = solution::comb_sort(vec![1_i64, 2_i64, 3_i64, 4_i64, 4_i64, 5_i64, 7_i64, 8_i64, 9_i64, 9_i64, 10_i64, 99_i64]); format!("{{\"v\":{}}}", encode_0(&v)) },
        _ => unreachable!(),
    }
}

const IDS: &[&str] = &["p000", "p001", "p002", "p003", "p004", "p005", "p006", "p007", "p008", "p009", "p010", "p011", "p012", "p013", "p014", "p015", "p016", "p017", "p018", "p019", "p020", "p021", "p022", "p023", "p024", "p025", "p026"];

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
