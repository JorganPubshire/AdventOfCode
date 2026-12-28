def check_straight(password_arr):
    count = 0
    for i in range(1, len(password_arr)):
        if password_arr[i] == password_arr[i - 1] + 1:
            count += 1
        else:
            count = 0
        if count == 2:
            return True
    return False

def check_banned(password_arr):
    banned = [ord("i"), ord("o"), ord("l")]
    for ban in banned:
        if ban in password_arr:
            return False
    return True

def check_pairs(password_arr):
    pairs = 0
    skip = False
    for i in range(1, len(password_arr)):
        if skip:
            skip = False
            continue
        if password_arr[i] == password_arr[i - 1]:
            pairs += 1
            skip = True
    return pairs >= 2

def is_valid_password(password_arr):
    return check_banned(password_arr) and check_pairs(password_arr) and check_straight(password_arr)

def increment_password(password_arr):
    for i in reversed(range(len(password_arr))):
        password_arr[i] += 1
        if password_arr[i] > ord("z"):
            password_arr[i] = ord("a")
        else:
            break

def next_valid_password(current_password):
    password_arr = []
    for c in current_password:
        password_arr.append(ord(c))
    increment_password(password_arr)
    while not is_valid_password(password_arr):
        increment_password(password_arr)
    new_password = ""
    for i in password_arr:
        new_password += chr(i)
    return new_password

def part1(data):
    return next_valid_password(data)

data_in = "hxbxwxba"
data_out = part1(data_in)
print(f"Part 1: {data_out}")
print(f"Part 2: {part1(data_out)}")