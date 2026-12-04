def parse_file(file_to_parse):
    with open(file_to_parse, "rt") as file:
        return [list(x.strip()) for x in file]


def task1(input):
    count = 0
    for i,row in enumerate(input):
        for j,char in enumerate(row):

            if (char == '#'):
                offset = 1
                diagonal = ''

                while (i+offset < len(input) and j+offset < len(row)):
                    diagonal = input[i+offset][j+offset]
                    #print(f"i: {i}, j: {j}, offset: {offset}, input length: {len(input)}, row length: {len(row)}")
                    #print(f"current: {char}, diag: {diagonal}, top right: {row[j+offset]}, bottom left: {input[i+offset][j]}")

                    if (diagonal == '#' and row[j+offset] == '#' and input[i+offset][j] == '#'):
                        count += 1

                    offset += 1

    return count



def test():
    results = [1,1,1,1,2,2,2,2,5,30]
    for i in range(1,11):
        parsed_file = parse_file(f"./Day3/tests/test{i}.txt")
        count = task1(parsed_file)
        print(f"Test {i}:", f"Sucsess expecting {results[i-1]} and got {count}" if (count == results[i-1]) else f"Fail: Expected {results[i-1]} but got {count}")


if __name__ == "__main__":

    test()
    #print(f"Result Task1: {task1(parse_file("./Day3/input.txt"))}")