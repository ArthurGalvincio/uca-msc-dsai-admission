import sys

def calculate_dog_years(human_years):
    if human_years < 0:
        raise ValueError("Please enter a positive number.")
    if human_years <= 2:
        return human_years * 10.5
    return 21 + (human_years - 2) * 4

def run_manual():
    try:
        human_years = float(input("Enter the number of human years: "))
        dog_years = calculate_dog_years(human_years)
        print(f"The equivalent in dog years is {dog_years}")
    except ValueError as e:
        print(f"Error: {e}")

def run_tests():
    print("Running Test Cases: Exercise VII")
    test_cases = [1.5, 5, -1]
    for years in test_cases:
        try:
            print(f"Human years: {years} -> Dog years: {calculate_dog_years(years)}")
        except ValueError as e:
            print(f"Human years: {years} -> Error: {e}")

if __name__ == "__main__":
    if "--test" in sys.argv:
        run_tests()
    else:
        run_manual()