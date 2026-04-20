def print_multiplication_table(n):
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            print(f"{i * j:4}", end="")
        print()

def main():
    try:
        n = int(input("Enter the table size (e.g. 10): "))
        if n < 1:
            raise ValueError
    except ValueError:
        print("Please enter a positive integer.")
        return
    print_multiplication_table(n)

if __name__ == "__main__":
    main()
