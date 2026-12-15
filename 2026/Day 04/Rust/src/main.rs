use std::{collections::HashSet, io};

fn main() {
    let barcodes = io::stdin()
        .lines()
        .collect::<Result<Vec<String>, io::Error>>()
        .unwrap();
    println!("{}", barcodes.iter().map(|b| num_instructions(b)).sum::<usize>());
    println!("{}", num_instructions(&barcodes.join("")))
}

fn num_instructions(barcode: &str) -> usize {
    for i in 1..(barcode.len()) {
        if (0..i)
            .map(|j| {
                barcode
                    .char_indices()
                    .filter(|(k, _)| k % i == j)
                    .map(|(_, c)| c)
                    .collect::<HashSet<char>>()
            })
            .all(|s| s.len() == 1 || (s.len() == 2 && s.contains(&'?')))
        {
            return i;
        }
    }
    barcode.len()
}
