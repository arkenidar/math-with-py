def digits_sum_calc_pythonic_intermediate_steps(number):

    while True:
        number_string = str(number)
        digits_list = list(number_string)
        number_digits = list(map(int, digits_list))
        digits_sum = sum(number_digits)
        if digits_sum == number:
            break
        number = digits_sum

    return digits_sum


def digits_sum_calc_pythonic_reduced_steps(number):

    while True:
        digits_sum = sum(map(int, str(number)))
        if digits_sum == number:
            break
        number = digits_sum

    return digits_sum


def digits_sum_calc_iterative_str(number):

    while True:
        digits_sum = 0
        for digit in str(number):
            digits_sum += int(digit)
        if digits_sum == number:
            break
        number = digits_sum

    return digits_sum


def digits_sum_calc_iterative_no_str(number):

    while True:
        digits_sum = 0
        n = number
        while n > 0:
            digits_sum += n % 10
            n //= 10
        if digits_sum == number:
            break
        number = digits_sum

    return digits_sum


# Choose one of the implementations to use
digits_sum_calc = digits_sum_calc_iterative_no_str


def main_for_digits_sum():
    while True:
        try:
            input_str = input("\n integer? (for Digits Sum) ")
            if input_str.strip():
                number = int(input_str)
                digits_sum = digits_sum_calc(number)
                print("digits_sum", digits_sum)
            else:
                print("No input provided. Exiting the program.")
                break
        except ValueError:
            print("Invalid input. Please enter an integer.")
        except EOFError:
            print("\nEOFError detected. Exiting the program.")
            break


def main_for_multiplication_table():
    while True:
        try:
            input_str = input("\n integer? (for Multiplication Table) ")
            if input_str.strip():
                number = int(input_str)
            else:
                print("No input provided. Exiting the program.")
                break

            list_of_numbers = [i * number for i in range(1, 11)]
            print("list_of_numbers", list_of_numbers)

            list_of_digits_sums = list(map(digits_sum_calc, list_of_numbers))
            print("list_of_digits_sums", list_of_digits_sums)
        except ValueError:
            print("Invalid input. Please enter an integer.")
        except EOFError:
            print("\nEOFError detected. Exiting the program.")
            break


if __name__ == "__main__":
    main_for_digits_sum()
    main_for_multiplication_table()
