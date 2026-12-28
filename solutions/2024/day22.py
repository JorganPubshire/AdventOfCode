file = open("../input/day22.in", "r")
starting_numbers = list(map(lambda x: int(x.strip()), file.readlines()))
file.close()

def mix(secret, num):
    secret ^= num
    return secret

def prune(secret):
    secret %= 16777216
    return secret

def evolve(secret):
    secret = prune(mix(secret, secret*64))
    secret = prune(mix(secret, secret//32))
    secret = prune(mix(secret, secret*2048))
    return secret

total = 0
for start_num in starting_numbers:
    secret_num = start_num
    for i in range(2000):
        secret_num = evolve(secret_num)
    print(f"{start_num}: {secret_num}")
    total += secret_num

print(total)