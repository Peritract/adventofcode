def load_input(source):
    with open(source) as f:
        data = [x.strip() for x in f.readlines()]
    if len(data) == 1:
        data = data[0]
    return data
    
def preprocess_data_star_1(data):
    return [[int(x) if x.isnumeric() else x for x in x.split()] for x in data]

def preprocess_data_star_2(data):
    data = [d[::-1] for d in data]
    nums = []
    last = 0
    print(data)
    for i in range(len(data[0])):
        print(i, [d[i] == " " for d in data])
        if all(d[i] == " " for d in data):
            nums.append([d[last:i+1] for d in data])
            last = i + 1
    return nums

def chain_calculation(data, symbol):
    total = 0 if symbol == "+" else 1
    for x in data:
        if symbol == "+":
            total += x
        else:
            total = total * x
    return total

def first_star(data):
    total = 0
    for i in range(len(data[0])):
        sym = data[-1][i]
        nums = [r[i] for r in data[:-1]]
        total += chain_calculation(nums, sym)
    return total

def interpret_nums(nums: list[int]) -> list[int]:
    digits = [str(x) for x in nums]
    pad_length = max(len(d) for d in digits)
    digits = [d.rjust(pad_length, "X") for d in digits]
    print(digits)
    nums = []
    for i in range(pad_length):
        nums.append(int("".join(d[i] for d in digits)))
    return nums[::-1]
    
def second_star(data):
    print(data)
    # total = 0
    # for i in range(len(data[0])):
    #     sym = data[-1][i]
    #     nums = [r[i] for r in data[:-1]]
    #     nums = interpret_nums(nums)
    #     print(nums, chain_calculation(nums[::-1], sym))
    #     total += chain_calculation(nums, sym)
    # return total

def solution(source):
    data = load_input(source)
    print("Day 4")
    print("First star:", str(first_star(preprocess_data_star_1(data))))
    print("Second star:", str(second_star(preprocess_data_star_2(data))))
    print("-------------------------------------")


if __name__ == "__main__":
    solution("input.txt")
