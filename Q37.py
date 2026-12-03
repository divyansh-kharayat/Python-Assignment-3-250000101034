# Q37: Find the second-largest element in a list
def read_numbers(prompt):
    while True:
        raw = input(prompt).replace(",", " ").split()
        try:
            numbers = [float(item) for item in raw]
        except ValueError:
            print("Invalid input. Please enter numbers only.")
            continue
        if len(numbers) < 2:
            print("Please enter at least two numbers.")
            continue
        return numbers


def main():
    numbers = read_numbers("Enter list elements separated by spaces: ")
    unique = sorted(set(numbers), reverse=True)
    if len(unique) < 2:
        print("No second-largest value (all values are equal).")
        return
    print("Second-largest =", unique[1])


if __name__ == "__main__":
    main()
