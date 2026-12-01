from collections import Counter

def load_input(source):
    with open(source) as f:
        data = [int(x.strip()) for x in f.readlines()]
    if len(data) == 1:
        data = data[0]
    return data
    
def first_star(data):
    c = Counter(data)
    ids = [res[0] for res in c.most_common(3)]
    return ids[0] * ids[1] * ids[2]

def second_star(data):
    c = list(Counter(data).items())
    c = sorted(c, key=lambda x: x[1])[:3]
    val = 1
    for id, count in c:
        val *= id
    return val
    



def solution(source):
    data = load_input(source)
    print("Day 1")
    print("First star:", str(first_star(data)))
    print("Second star:", str(second_star(data)))
    print("-------------------------------------")


if __name__ == "__main__":
    solution("input.txt")
