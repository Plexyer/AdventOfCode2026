ORDER = "roygbv"
NEW_ORDER = "rvbgyo"

def task1(instruction):
    result = 0
    prev_index = 0
    for curr in instruction:
        curr_index = ORDER.index(curr)
        diff = curr_index - prev_index
        if (diff >= 0):
            add = diff if (diff >= 1) else 6
            result += add
        else:
            add = 6 + diff
            result += add
        prev_index = curr_index

    return result



def task2(instruction):
    count = {}
    orderd_instruction = ""
    for color in instruction:
        count.setdefault(color, 0)
        count[color] += 1

    for i in NEW_ORDER:
        concat = ""
        if (count.get(i) == None): 
            continue
        for n in range(count.get(i)):
            concat = concat + i
        orderd_instruction = orderd_instruction + concat

    return task1(orderd_instruction)



def task2_brute_force(instruction):
    result = -5

    count = {}
    for color in instruction:
        count.setdefault(color, 0)
        count[color] += 1

    for i in count.values():
        result += i * 6

    return result


def test():
    instruction1 = [("obbvb", 16), ("roygbv", 11), ("vbgyor", 30), ("vvvvvv", 35)]
    instruction2 = [("rybryb", 32), ("vrvbvg", 33), ("groovyyoyo", 55), ("roygbvroygbvroygbv", 103)]

    for i in instruction1:
        result = task1(i[0])
        print("Test", i[0] + ":", "Succsses" if result == i[1] else "Fail, expected " + str(i[1]) + " but got " + str(result))

    for i in instruction2:
            result = task2(i[0])
            print("Test", i[0] + ":", "Succsses" if result == i[1] else "Fail, expected " + str(i[1]) + " but got " + str(result))
    


if __name__ == "__main__":
    main_instruction = "goobbvvbgrgbgvgbgbgrvvvbborbooorvgobgvvvrrbvrbgoogvrggoggboogvroggvbvvgbgrbgvoovgvvrbogvbbobgovbbgbvbgovgbobbgbvgobgbgggbbbgvggbrrvboggggrrrrbvvrrgbbovgvobogboggggbogvvoovbrvbbgvoovobogovbrbrbovggrgrrvgvvbgrvrvrgrrvbrogvbrggoovobrgbvbbgbbvogbbrvvbgbbbgvggbogvobgovgorogovvgorvgbrogbrbbvoobgrovboogovbbgoggrogovgbgrbgvbgrbgovbbvvovbborboogbrvorgoogvogbbvogbvvbbbbggggbbobgvrvoorbrgvgbgbbvogrbogbovrvobvvvvbbgbvbbvogobgrobvvbgbbrbbvvbggogbbbbrrrbbvgrgbgvrbrbrorvogggogvbboggrbrovbgrbrroobooogbvgvggbovgogbggrvovrggrgogbgbovbbgbogvgbrbbvvorgboobgbvorrbvvgbobbggbgovgboogorbobogorbobovgobgbovvbobbbbvvoovvgoogbbroggvgbobbogggvgvggogrgboobvgggborvbbgvgbgoobbgborvbgvogvoobovovogbvovvoobbvvbbvvobgooobvgggovgogggvvgbbvgrrobrboovrbggobooovrogbbrvbbrbvrovgvvrggogrbbbbrbrobvovovvrovvgrgggvrogovbgggovboobgvbgvbvrvovrbgbobbvrgbvggvrvggvgvbbogoroogbvvbbgbborvgrgbbroboobobobbggvvobrggbvvorggbrbgrrgbbbrrbbgrbbvvgrvvrbbgrbrgbrbrbrbvgro"

    test()
    print(task1(main_instruction))
    print(task2(main_instruction))

    