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
             
    return top_three[0][0]*top_three[1][0]*top_three[2][0]


if __name__ == "__main__":
    test_input = [57,57,55,57,76,78,57,45,43,78,43,76,43,78,57,45,57,76,43,43,76]
    test_result = 186276

    input_data = json.load(open("Day1/input.JSON"))

    print("Test result: ", "Success" if main(test_input) == test_result else "Fail")
    print("Main result: ", main(input_data["numbers"]))