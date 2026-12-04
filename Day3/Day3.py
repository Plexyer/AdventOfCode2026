import numpy as np

def parse_file(file_to_parse):
    with open(file_to_parse, "rt") as file:
        return [list(x.strip()) for x in file]


def task1(input):
    count = 0 
    for i,row in enumerate(input):
        for j,char in enumerate(row):

            if (char == '#'):
                offset = 1

                while (i+offset < len(input) and j+offset < len(row)):
                    diagonal = input[i+offset][j+offset]
                    #print(f"i: {i}, j: {j}, offset: {offset}, input length: {len(input)}, row length: {len(row)}")
                    #print(f"current: {char}, diag: {diagonal}, top right: {row[j+offset]}, bottom left: {input[i+offset][j]}")

                    if (diagonal == '#' and row[j+offset] == '#' and input[i+offset][j] == '#'):
                        count += 1

                    offset += 1

    return count

def task2(input):
    width = len(input[0])
    height = len(input)
    trees = find_trees(input)
    count = 0
    print(f"Trees found: {trees}")

    for tree in trees:
        x, y = tree[0], tree[1]

        for x_offset in range(x, width):
            for y_offset in range(y, height):
                print(f"Current Tree: {x},{y} and offset {x_offset}, {y_offset}")

                if ((x+x_offset, y+y_offset) in trees):
                    total_offset = x_offset+y_offset
                    print(f"Total Offset: {total_offset}")

                    side_length = total_offset / np.sqrt(2)
                    

    
    return count


def find_trees(input):
    trees = set()
    for y,row in enumerate(input):
        for x,char in enumerate(row):
                if (char == "#"):
                    trees.add((x,y))

    return trees

def test_task1():
    results = [1,1,1,1,2,2,2,2,5,30]
    for i in range(1,11):
        parsed_file = parse_file(f"./Day3/tests_task1/test{i}.txt")
        count = task1(parsed_file)
        print(f"Test {i}:", f"Sucsess expecting {results[i-1]} and got {count}" if (count == results[i-1]) else f"Fail: Expected {results[i-1]} but got {count}")
    print()

def test_task2():
    results = [1,1,1,1,6,6,5,196]
    for i in range(1,9):
        parsed_file = parse_file(f"./Day3/tests_task2/test{i}.txt")
        count = task2(parsed_file)
        print(f"Test {i}:", f"Sucsess expecting {results[i-1]} and got {count}" if (count == results[i-1]) else f"Fail: Expected {results[i-1]} but got {count}")
    print()

if __name__ == "__main__":

    print(f"result: Expected 1 but got {task2(parse_file('./Day3/tests_task2/test1.txt'))}")

    #test_task1()
    #test_task2()
    #print(f"Result Task1: {task1(parse_file('./Day3/input.txt'))}")
    #print(f"Result Task2: {task2(parse_file('./Day3/input.txt'))}")