import sys

def edit_distance(s, t):
    if len(s) == 0: return len(t)
    if len(t) == 0: return len(s)
    
    cost = 0 if s[-1] == t[-1] else 1
    
    return min(
        edit_distance(s[:-1], t) + 1,
        edit_distance(s, t[:-1]) + 1,
        edit_distance(s[:-1], t[:-1]) + cost
    )

def run_manual():
    s_input = input("Enter first string: ")
    t_input = input("Enter second string: ")
    distance = edit_distance(s_input, t_input)
    print(f"The edit distance is: {distance}")

def run_tests():
    print("Running Test Cases: Exercise IX")
    cases = [("kitten", "sitting"), ("hello", "hello"), ("", "test")]
    for s, t in cases:
        print(f"Strings: '{s}' & '{t}' -> Edit distance: {edit_distance(s, t)}")

if __name__ == "__main__":
    if "--test" in sys.argv:
        run_tests()
    else:
        run_manual()