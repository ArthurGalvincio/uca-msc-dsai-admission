import sys
import math

def calculate_roots(a, b, c):
    if a == 0:
        raise ValueError("The value of 'a' cannot be zero for a quadratic equation.")
    
    discriminant = b**2 - 4*a*c
    
    if discriminant < 0:
        return ()
    elif discriminant == 0:
        return (-b / (2*a),)
    else:
        root1 = (-b + math.sqrt(discriminant)) / (2*a)
        root2 = (-b - math.sqrt(discriminant)) / (2*a)
        return (root1, root2)

def run_manual():
    try:
        a = float(input("Enter value for a: "))
        b = float(input("Enter value for b: "))
        c = float(input("Enter value for c: "))
        
        roots = calculate_roots(a, b, c)
        
        if len(roots) == 0:
            print("The equation has 0 real roots.")
        elif len(roots) == 1:
            print(f"The equation has 1 real root: {roots[0]}")
        else:
            print(f"The equation has 2 real roots: {roots[0]} and {roots[1]}")
    except ValueError as e:
        print(f"Error: {e}")

def run_tests():
    print("Running Test Cases: Exercise VIII")
    cases = [(1, 0, 1), (1, -2, 1), (1, -3, 2)]
    for a, b, c in cases:
        roots = calculate_roots(a, b, c)
        print(f"Eq: {a}x^2 + {b}x + {c} = 0 -> Found {len(roots)} real root(s): {roots}")

if __name__ == "__main__":
    if "--test" in sys.argv:
        run_tests()
    else:
        run_manual()