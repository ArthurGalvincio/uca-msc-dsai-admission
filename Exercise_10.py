import sys

class Triangle:
    def __init__(self, angle1, angle2, angle3):
        self.angle1 = angle1
        self.angle2 = angle2
        self.angle3 = angle3
        self.number_of_sides = 3

    def check_angles(self):
        return (self.angle1 + self.angle2 + self.angle3) == 180

def run_manual():
    my_triangle = Triangle(90, 30, 60)
    print(f"Number of sides: {my_triangle.number_of_sides}")
    print(f"Angles sum to 180: {my_triangle.check_angles()}")

def run_tests():
    print("Running Test Cases: Exercise X")
    cases = [(90, 30, 60), (90, 90, 90), (45.5, 44.5, 90)]
    for idx, angles in enumerate(cases, 1):
        t = Triangle(*angles)
        print(f"Test {idx} (Angles {angles}) -> Valid? {t.check_angles()} | Sides: {t.number_of_sides}")

if __name__ == "__main__":
    if "--test" in sys.argv:
        run_tests()
    else:
        run_manual()