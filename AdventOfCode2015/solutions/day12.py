from common.common import extract_nums, read_input
import json

def count_nums(payload):
    total = 0
    if isinstance(payload, dict):
        if "red" in payload.values():
            return 0
        for key in payload:
            total += count_nums(payload[key])
    elif isinstance(payload, list):
        for val in payload:
            total += count_nums(val)
    elif isinstance(payload, int):
        return payload
    elif isinstance(payload, str):
        return 0
    return total

def part2(data):
    payload = json.loads(data)
    return count_nums(payload)


tests = ["[1,2,3]", "{\"a\":2,\"b\":4}", "[[[3]]]", "{\"a\":{\"b\":4},\"c\":-1}", "{\"a\":[-1,1]}", "[-1,{\"a\":1}]", "[]", "{}"]
for i,test in enumerate(tests):
    print(f"Test {i+1}: {sum(extract_nums(test))}")

data_in = read_input(12)
print(f"Part 1: {sum(extract_nums(data_in[0]))}")
print(f"Part 2: {part2(data_in[0])}")