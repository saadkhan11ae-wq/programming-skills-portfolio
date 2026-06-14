def check_even_odd(number):
    if number % 2 == 0:
        return f"The number {number} is Even."
    else:
        return f"The number {number} is Odd."

def main():
    user_number = int(input("Enter a number: "))
    result_message = check_even_odd(user_number)
    print(result_message)

if __name__ == "__main__":
    main()