def look_and_say(data):
    output = ""
    prev = data[0]
    count = 1
    for i, cur in enumerate(data):
        if i == 0:
            continue
        if cur == prev:
            count += 1
        else:
            output += str(count) + prev
            prev = cur
            count = 1
    output += str(count) + prev
    return output

def mini(data):
    for i in range(5):
        data = look_and_say(data)
        # print(data)
    return len(data)

def part1(data):
    for i in range(40):
        data = look_and_say(data)
    return len(data)

def part2(data):
    for i in range(50):
        data = look_and_say(data)
    return len(data)

data_mini = "1"
data_in = "1113222113"
print(f"Mini: {mini(data_mini)}")
print(f"Part 1: {part1(data_in)}")
print(f"Part 2: {part2(data_in)}")