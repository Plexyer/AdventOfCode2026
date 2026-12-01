import json

def main(input_data):

    counts =  {}
    top_three = [(0, 0), (0, 0), (0, 0)]

    for number in input_data:
        if number in counts:
            counts[number] += 1
        else:
            counts[number] = 1

    for number in counts:
        value = counts[number]
        if value > top_three[2][1]:
            if value > top_three[1][1]:
                if value > top_three[0][1]:
                    top_three.insert(0,(number, value))
                    top_three.pop()
                else:
                    top_three.insert(1,(number, value))
                    top_three.pop()
            else:
                top_three.insert(2,(number, value))
                top_three.pop()

    bottom_three = top_three.copy()

    for number in counts:
            value = counts[number]
            if value < bottom_three[2][1]:
                if value < bottom_three[1][1]:
                    if value < bottom_three[0][1]:
                        bottom_three.insert(0,(number, value))
                        bottom_three.pop()
                    else:
                        bottom_three.insert(1,(number, value))
                        bottom_three.pop()
                else:
                    bottom_three.insert(2,(number, value))
                    bottom_three.pop()

    result_task1 = top_three[0][0]*top_three[1][0]*top_three[2][0]
    result_task2 = bottom_three[0][0]*bottom_three[1][0]*bottom_three[2][0]

    return [result_task1,result_task2]


if __name__ == "__main__":
    test_input = [57,57,55,57,76,78,57,45,43,78,43,76,43,78,57,45,57,76,43,43,76]
    test_result_task1 = 186276
    test_result_task2 = 193050

    input_data = json.load(open("Day1/input.JSON"))

    test_restults = main(test_input)
    main_results = main(input_data["numbers"])

    print("Test result Task 1: ", "Success" if test_restults[0] == test_result_task1 else "Fail")
    print("Test result Task 2: ", "Success" if test_restults[1] == test_result_task2 else "Fail")
    print("Main result Task 1: ", main_results[0])
    print("Main result Task 2: ", main_results[1])