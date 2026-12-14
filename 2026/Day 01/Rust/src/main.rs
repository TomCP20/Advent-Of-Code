use std::io;
 use std::collections::HashMap; 

fn main() {
    let numbers: Vec<i32> = io::stdin()
        .lines()
        .map(|x| x.unwrap().parse::<i32>().unwrap())
        .collect();
    let mut counter: HashMap<i32, i32> = HashMap::new();

    for number in numbers {
        *counter.entry(number).or_default() += 1;
    }

    let mut count_vec: Vec<(&i32, &i32)> = counter.iter().collect();
    count_vec.sort_by(|a, b| b.1.cmp(a.1));

    println!("{:?}", count_vec[..3].iter().map(|a| a.0).product::<i32>());
    println!("{:?}", count_vec[count_vec.len()-3..].iter().map(|a| a.0).product::<i32>());
}
