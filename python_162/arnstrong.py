num = int(input("Enter a number: "))
num_str = str(num)
order = len(num_str)
sum_of_powers = sum(int(digit) ** order for digit in num_str)
if num == sum_of_powers:
    print("number is an Armstrong number.")
else:
    print("number is not an Armstrong number.")
