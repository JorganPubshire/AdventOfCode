file = open ("../input/day1.in", "r")
list1 = []
freq = {}

for line in file:
    split = line.strip().split("   ")
    key = int(split[0])
    val = int(split[1])
    list1.append(key)

    if val in freq:
        freq[val] += 1
    else:
        freq[val] = 1
    
sim = 0
for key in list1:
    if key in freq:
        sim += key * freq[key]

print(sim)
