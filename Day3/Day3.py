def parse_file(file_to_parse):
    matrix = [[""]]

    with open(file_to_parse, "rt") as file:
        file = file.read().strip()
        print("file:\n" + file)
        j = 0
        for i, char in enumerate(file):
            print("i:", i)
            print("char:", char)
            print("Matrix:")
            if (char == ""):
                matrix.append([])
            else:
                matrix[i].append(char)

        return matrix




def test():
    for i in range(1,11):
        print(f"Test {i}:", parse_file(f"./Day3/tests/test{i}.txt"))


if __name__ == "__main__":

    test()