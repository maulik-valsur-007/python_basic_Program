def add(farg, *args):
    print("Formal argument =", farg)
    sum1 = 0
    for i in args:
        sum1 += i
    print("Sum of all numbers =", (farg + sum1))
add(5, 10)
add(15, 20, 25, 30)
