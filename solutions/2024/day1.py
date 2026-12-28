file = open ("../input/day1.in", "r")
list1 = []
list2 = []

for line in file:
    split = line.strip().split("   ")
    list1.append(int(split[0]))
    list2.append(int(split[1]))

list1.sort()
list2.sort()

diff = 0

for i in range(0, len(list1)):
   diff += abs(list1[i] - list2[i])

print(diff)
