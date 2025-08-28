def main():
    number = get_number()
    meow(number)


def get_number():
    while True:
        try:
            n = int(input("How many times should I meow? "))
            if n > 0:
                return n
            else:
                print("Please enter a positive integer.")
        except ValueError:
            print("Invalid input. Please enter a number.")



def meow(n):
    for _ in range(n):
        print("Meow")


main()