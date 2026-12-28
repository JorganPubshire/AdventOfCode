file = open("../input/day22.in", "r")
starting_numbers = list(map(lambda x: int(x.strip()), file.readlines()))
file.close()

price_memo = {}

class SecretNumber:
    def __init__(self, value):
        self.value = value
        self.value_history = []
        self.price_history = []
        self.change_history = []
        self.update_history()

    def update_history(self):
        if len(self.value_history) == 5:
            self.value_history.pop(0)
            self.price_history.pop(0)
        if len(self.change_history) == 4:
            self.change_history.pop(0)
        self.value_history.append(self.value)
        self.price_history.append(self.get_price())
        if len(self.price_history) > 1:
            self.change_history.append(self.get_change())

    def get_value_history(self):
        return tuple(self.value_history)

    def get_price_history(self):
        return tuple(self.price_history)

    def get_change_history(self):
        return tuple(self.change_history)

    def mix(self, num):
        self.value ^= num
        return self

    def prune(self):
        self.value %= 16777216
        return self

    def evolve(self):
        self.mix(self.value*64).prune()
        self.mix(self.value//32).prune()
        self.mix(self.value*2048).prune()
        self.update_history()
        return self

    def get_price(self):
        return self.value % 10

    def get_value(self):
        return self.value

    def get_change(self):
        return self.get_price() - self.price_history[-2]

for start_num in starting_numbers:
    secret_num = SecretNumber(start_num)
    sequences = set()
    for i in range(2000):
        secret_num.evolve()
        if i > 4:
            sequence = secret_num.get_change_history()
            if sequence not in sequences:
                sequences.add(sequence)
                if sequence not in price_memo:
                    price_memo[sequence] = 0
                price_memo[sequence] += secret_num.get_price()
    # print(f"{start_num}: {secret_num.get_value()}")

best_sequence = None
best_bananas = 0
for sequence in price_memo:
    if price_memo[sequence] > best_bananas:
        best_sequence = sequence
        best_bananas = price_memo[sequence]

print(f"{best_sequence}: {best_bananas}")