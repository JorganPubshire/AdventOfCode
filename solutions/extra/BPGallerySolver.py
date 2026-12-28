import re

answer_len = int(input("How many letters?: "))
options = ["^"]
for i in range(answer_len):
    options.append("[" + input("Enter all options for letter #" + str(i+1) + " (no spaces or commas): ") + "]")
options.append("$")
regex = re.compile("".join(options))
print(regex)

matches = []
with open("../../words_alpha.txt", 'r') as file:
    for line in file.readlines():
        # print(f"testing {line}")
        match = re.match(regex, line)
        if match:
            matches.append(match.group())
    print(matches)