from common.common import read_input, extract_nums, scale_tuple

def generate_proportions(num_ingredients, max_num):
    proportions = []
    if num_ingredients == 1:
        proportions.append([max_num])
    else:
        for num in range(max_num+1):
            sub_proportions = generate_proportions(num_ingredients-1, max_num - num)
            for sub_prop in sub_proportions:
                new_prop = [num]
                new_prop.extend(sub_prop)
                proportions.append(new_prop)
    return proportions

def part1(data):
    props = generate_proportions(len(data), 100)
    max_score = 0
    max_prop = []
    for prop in props:
        scaled_ingredients = []
        for i in range(len(prop)):
            scaled_ingredients.append(scale_tuple(ingredients[i], prop[i]))
        capacity = 0
        durability = 0
        flavor = 0
        texture = 0
        for ing in scaled_ingredients:
            capacity += ing[0]
            durability += ing[1]
            flavor += ing[2]
            texture += ing[3]
        capacity = max(capacity,0)
        durability = max(durability,0)
        flavor = max(flavor,0)
        texture = max(texture,0)
        score = capacity * durability * flavor * texture
        if score > max_score:
            max_score = score
            max_prop = prop
    print(max_prop)
    return max_score

def part2(data):
    props = generate_proportions(len(data), 100)
    max_score = 0
    max_prop = []
    for prop in props:
        scaled_ingredients = []
        for i in range(len(prop)):
            scaled_ingredients.append(scale_tuple(ingredients[i], prop[i]))
        capacity = 0
        durability = 0
        flavor = 0
        texture = 0
        calories = 0
        for ing in scaled_ingredients:
            capacity += ing[0]
            durability += ing[1]
            flavor += ing[2]
            texture += ing[3]
            calories += ing[4]
        capacity = max(capacity, 0)
        durability = max(durability, 0)
        flavor = max(flavor, 0)
        texture = max(texture, 0)
        calories = max(calories, 0)
        score = capacity * durability * flavor * texture
        if score > max_score and calories == 500:
            max_score = score
            max_prop = prop
    print(max_prop)
    return max_score

data_in = read_input(15)
ingredients = []
for line in data_in:
    ingredients.append(tuple(extract_nums(line)))
print(f"Part 1: {part1(ingredients)}")
print(f"Part 2: {part2(ingredients)}")