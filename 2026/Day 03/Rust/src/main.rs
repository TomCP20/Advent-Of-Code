use std::{cmp::min, collections::HashSet, io};

fn main() {
    let lines: Vec<String> = io::stdin().lines().collect::<Result<Vec<String>, io::Error>>().unwrap();
    let mut trees: HashSet<(i32, i32)> = HashSet::new();

    for (y, row) in lines.iter().enumerate() {
        for (x, c) in row.char_indices() {
            if c == '#' {
                trees.insert((x.try_into().unwrap(), y.try_into().unwrap()));
            }
        }
    }
    println!("{}", part_1(&trees));
    println!("{}", part_2(&trees));
}

fn part_1(trees: &HashSet<(i32, i32)>) -> i32 {
    let w = trees.iter().map(|(x, _)| x).max().unwrap() + 1;
    let h = trees.iter().map(|(_, y)| y).max().unwrap() + 1;
    let mut count = 0;
    for (x, y) in trees.iter() {
        for d in 1..min(h - y, w - x) {
            if trees.contains(&(x + d, *y)) & trees.contains(&(*x, y + d)) & trees.contains(&(x + d, y + d)) {
                count += 1;
            }
        }
    }
    count
}

fn part_2(trees: &HashSet<(i32, i32)>) -> i32 {
    let mut trees_vec: Vec<_> = trees.iter().collect();
    trees_vec.sort();
    let mut count = 0;
    for i in 0..(trees_vec.len()-1) {
        for j in i+1..trees_vec.len() {
            let a = trees_vec[i];
            let b = trees_vec[j];
            let delta = (b.0 - a.0, b.1-a.1);
            if delta.1 <= 0 {
                continue;
            }
            let c = &(b.0 - delta.1, b.1 + delta.0);
            let d = &(a.0 - delta.1, a.1 + delta.0);
            if trees.contains(c) & trees.contains(d) {
                count += 1;
            }
        }
    }
    count
}
