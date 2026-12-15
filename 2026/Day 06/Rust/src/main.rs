use std::{
    collections::{HashMap, HashSet, VecDeque},
    io,
};

type Coords = HashMap<i32, ((i32, i32), HashMap<i32, i32>)>;

fn main() {
    let mut graph: HashMap<i32, HashSet<i32>> = HashMap::new();
    let lines = io::stdin()
        .lines()
        .collect::<Result<Vec<String>, io::Error>>()
        .unwrap();
    for line in lines {
        let dash = line.find('-').unwrap();
        let a = line[..dash].parse::<i32>().unwrap();
        let b = line[dash + 1..]
            .split(",")
            .map(|s| s.parse::<i32>().unwrap())
            .collect::<HashSet<i32>>();
        graph.entry(a).or_default().extend(&b);
        for light in b {
            graph.entry(light).or_default().insert(a);
        }
    }
    let part_1 = graph
        .keys()
        .map(|node| {
            let distances = bfs(&graph, node);
            (*node, *distances.values().max().unwrap())
        })
        .min_by_key(|x| x.1)
        .unwrap()
        .0;
    println!("{part_1}");

    let mut coords: Coords = HashMap::new();
    coords.insert(1, ((47, 30), bfs(&graph, &1)));
    coords.insert(2, ((29, 59), bfs(&graph, &2)));
    coords.insert(3, ((56, 35), bfs(&graph, &3)));

    for node in graph.keys() {
        if coords.contains_key(node) {
            continue;
        }
        let Some(point) = trilateration(&coords, node) else {
            continue;
        };
        coords.insert(*node, (point, bfs(&graph, node)));
        if let Some(result) = trilateration(&coords, &2026) {
            println!("{},{}", result.0, result.1);
            return;
        }
    }
}

fn bfs(graph: &HashMap<i32, HashSet<i32>>, start: &i32) -> HashMap<i32, i32> {
    let mut distances: HashMap<i32, i32> = HashMap::new();
    distances.insert(*start, 0);
    let mut queue = VecDeque::from([start]);

    while !queue.is_empty() {
        let node = queue.pop_front().unwrap();
        for neighbor in graph.get(node).unwrap() {
            if !distances.contains_key(neighbor) {
                distances.insert(*neighbor, distances.get(node).unwrap() + 1);
                queue.push_back(neighbor);
            }
        }
    }
    distances
}

fn trilateration(coords: &Coords, goal: &i32) -> Option<(i32, i32)> {
    let mut intersection: HashSet<(i32, i32)> = HashSet::new();

    for ((x, y), distances) in coords.values() {
        let d = distances.get(goal).unwrap();
        let mut edge_points: HashSet<(i32, i32)> = HashSet::new();
        for dx in 0..=*d {
            let dy = d - dx;
            edge_points.insert((x + dx, y + dy));
            edge_points.insert((x + dx, y - dy));
            edge_points.insert((x - dx, y + dy));
            edge_points.insert((x - dx, y - dy));
        }
        if intersection.is_empty() {
            intersection = edge_points;
        } else {
            intersection = &intersection & &edge_points;
        }
    }
    if intersection.len() == 1 {
        return Some(*intersection.iter().next().unwrap());
    }
    None
}
