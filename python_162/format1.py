n1,n2,n3=1,2,3
print("number1={0}".format(n1))
print("number1={0},number2={1},number3={2}".format(n1,n2,n3))
print("number1={1},number2={0},number3={2}".format(n1,n2,n3))
name,salary='ravi',12500.75
print("hello{0},your salary is {1}".format(name,salary))
print("hello{n},your salary is{s}".format(n=name,s=salary))
print("hello{:s},your salary is {:2f} ".format(name,salary))
print("hello %s,your salary is %2f"%(name,salary))
