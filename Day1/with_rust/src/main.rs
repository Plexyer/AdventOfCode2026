use std::collections::HashMap;
use serde::{Deserialize, Serialize};
use serde_json::from_str;

#[derive(Serialize, Deserialize)]
struct Numbers {
    numbers: Vec<u32>
}

fn task1()

fn main() {
    let test_input = [57,57,55,57,76,78,57,45,43,78,43,76,43,78,57,45,57,76,43,43,76]
    test_result_task1 = 186276
    test_result_task2 = 193050

    let input = std::fs::read_to_string("input.JSON")
        .expect("Failed to read input.JSON");
    let numbers: Numbers = from_str(&input)
        .expect("Failed to parse input.JSON");

    test_restults = main(test_input)
    main_results = main(input_data["numbers"])

    print("Test result Task 1: ", "Success" if test_restults[0] == test_result_task1 else "Fail")
    print("Test result Task 2: ", "Success" if test_restults[1] == test_result_task2 else "Fail")
    print("Main result Task 1: ", main_results[0])
    print("Main result Task 2: ", main_results[1])
}
