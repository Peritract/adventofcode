def load_input(source):
    with open(source) as f:
        data = f.read()
    return data
    
def preprocess_data(data):
    fresh, available = data.split("\n\n")
    fresh = [x.split("-") for x in fresh.split("\n")]
    return {
        "fresh": [range(int(x[0]), int(x[1]) + 1) for x in fresh],
        "available": [int(x) for x in available.split('\n')]
    }

def first_star(data):
    fresh = 0
    for i in data["available"]:
        fresh += any(i in r for r in data["fresh"])
    return fresh

def is_contained_by(r1, r2) -> bool:
    return r1[0] <= r2[0] and r1[1] >= r2[1]

def is_lower_extension(r1, r2) -> bool:
    #      start earlier      
    return r1[0] >= r2[0] and r1[1] <= r2[1]

def is_upper_extension(r1, r2) -> bool:
    return r1[0] <= r2[0] and r1[1] <= r2[1]

def second_star(data):
    final_ranges = []

    # For each starting range
    for r in data["fresh"]:
        print(r)
        # Compare with each stored range
        for r2 in final_ranges:
            print("->", r2)
            if is_contained_by(r2, r):
                print("C")
                break
            elif is_lower_extension(r2, r):
                print("L")
                break
            elif is_upper_extension(r2, r):
                print("U")
                break
        final_ranges.append(r)
                

def solution(source):
    data = preprocess_data(load_input(source))
    print("Day 5")
    print("First star:", str(first_star(data)))
    print("Second star:", str(second_star(data)))
    print("-------------------------------------")


if __name__ == "__main__":
    solution("input.txt")
