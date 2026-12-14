use std::io;

fn main() {
    let mut program = String::new();
    let _ = io::stdin().read_line(&mut program);
    println!("{}", find_distance(&program));
    let mut chars = program.chars().collect::<Vec<_>>();
    chars.sort_by_key(|x| get_index("rvbgyo", x));
    let program = chars.iter().collect::<String>();
    println!("{}", find_distance(&program));
}

fn find_distance(program: &str) -> i32 {
    program.chars().fold(0, |pos: i32, instr: char| {
        pos + (get_index("roygbv", &instr) - pos - 1).rem_euclid(6) + 1
    })
}

fn get_index(s: &str, ch: &char) -> i32 {
    s.chars()
        .position(|c| c == *ch)
        .unwrap()
        .try_into()
        .unwrap()
}
