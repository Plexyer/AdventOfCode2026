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
    result = 0

    count = {}
    for color in instruction:
        count.setdefault(color, 0)
        count[color] += 1

    print("count:", count)
    print("len(count):", len(count))

    match (len(count)):
        case 6: 
            result = -6
        case 5: 
            result = -5
        case 4: 
            result = -4 
        case 3:
            result = -3
        case 2:
            result = -2
        case 1:
            result = -1
        case _:
            result = 0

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
            result = task2_brute_force(i[0])
            print("Test", i[0] + ":", "Succsses" if result == i[1] else "Fail, expected " + str(i[1]) + " but got " + str(result))
    


if __name__ == "__main__":
    main_instruction = "goobbvvbgrgbgvgbgbgrvvvbborbooorvgobgvvvrrbvrbgoogvrggoggboogvroggvbvvgbgrbgvoovgvvrbogvbbobgovbbgbvbgovgbobbgbvgobgbgggbbbgvggbrrvboggggrrrrbvvrrgbbovgvobogboggggbogvvoovbrvbbgvoovobogovbrbrbovggrgrrvgvvbgrvrvrgrrvbrogvbrggoovobrgbvbbgbbvogbbrvvbgbbbgvggbogvobgovgorogovvgorvgbrogbrbbvoobgrovboogovbbgoggrogovgbgrbgvbgrbgovbbvvovbborboogbrvorgoogvogbbvogbvvbbbbggggbbobgvrvoorbrgvgbgbbvogrbogbovrvobvvvvbbgbvbbvogobgrobvvbgbbrbbvvbggogbbbbrrrbbvgrgbgvrbrbrorvogggogvbboggrbrovbgrbrroobooogbvgvggbovgogbggrvovrggrgogbgbovbbgbogvgbrbbvvorgboobgbvorrbvvgbobbggbgovgboogorbobogorbobovgobgbovvbobbbbvvoovvgoogbbroggvgbobbogggvgvggogrgboobvgggborvbbgvgbgoobbgborvbgvogvoobovovogbvovvoobbvvbbvvobgooobvgggovgogggvvgbbvgrrobrboovrbggobooovrogbbrvbbrbvrovgvvrggogrbbbbrbrobvovovvrovvgrgggvrogovbgggovboobgvbgvbvrvovrbgbobbvrgbvggvrvggvgvbbogoroogbvvbbgbborvgrgbbroboobobobbggvvobrggbvvorggbrbgrrgbbbrrbbgrbbvvgrvvrbbgrbrgbrbrbrbvgro"

    test()
    print(task1(main_instruction))
    print(task2_brute_force(main_instruction))

    