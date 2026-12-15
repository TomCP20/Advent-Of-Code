use std::{collections::{HashSet, VecDeque}, io};

fn main() {
    let mut input = String::new();
    let _ = io::stdin().read_line(&mut input);
    let buttons: Vec<&str> = input.split(" ").collect::<Vec<_>>();
    println!("{}", bfs(&buttons, 3).iter().sum::<usize>());
    println!("{}", bfs(&buttons, -1).iter().sum::<usize>());
}

fn bfs(buttons: &Vec<&str>, max_depth: i32) -> HashSet<usize> {
    let mut visited = HashSet::from([0]);
    let mut queue = VecDeque::from([(0, 0)]);
    while !queue.is_empty() {
        let (node, depth) = queue.pop_front().unwrap();
        if depth == max_depth {
            continue;
        }  
        for neighbor in buttons.iter().map(|b| get_value(b, node)) {
            if (neighbor < 10000) & !visited.contains(&neighbor) {
                visited.insert(neighbor);
                queue.push_back((neighbor, depth + 1));
            }
        }
    }
    visited
}

fn get_value(button: &str, x: usize) -> usize {
    match &button[1..button.len() - 1] {
        "oct" => format!("{x:o}").parse::<usize>().unwrap(),
        "bksp" => x / 10,
        s if s.starts_with('*') => x * s[1..].parse::<usize>().unwrap(),
        s if s.starts_with('/') => x / s[1..].parse::<usize>().unwrap(),
        s if s.contains("->") => x.to_string().replace(&s[0..=0], &s[3..=3]).parse::<usize>().unwrap(),
        s => x * 10 + s.parse::<usize>().unwrap(),
    }
}
