def load_input(source):
    with open(source) as f:
        data = f.read().strip()
    if len(data) == 1:
        data = data[0]
    return data


def first_star(data):
    dist = 0
    path = "roygbv"
    curr = 0
    for step in data:
        next_i = path.index(step)
        length = next_i - curr
        if length <= 0:
            length += 6
        dist += length
        curr = next_i
    return dist


def get_dist(curr, step):
    path = "roygbv"
    next_i = path.index(step)
    length = next_i - curr
    if length <= 0:
        length += 6
    return length


def second_star(data):
    final_order = ""
    curr = 0
    steps = [x for x in data]
    for i in range(len(data)):
        best = None
        best_dist = 0
        for poss in set(steps):
            n_dist = get_dist(curr, poss)
            if best == None or n_dist > best_dist:
                best = poss
                best_dist = n_dist
        curr = "roygbv".index(best)
        final_order += best
        steps.remove(best)
    return first_star(final_order)


def solution(source):
    data = load_input(source)
    print("Day 2")
    print("First star:", str(first_star(data)))
    print("Second star:", str(second_star(data)))
    print("-------------------------------------")


if __name__ == "__main__":
    solution("input.txt")
