def sum_sub_mul_dev(a,b):
    c=a+b
    d=a-b
    e=a*b
    f=a/b
    return c,d,e,f
t=sum_sub_mul_dev(10,5)
print(t)
print("The Results Are")
for i in t:
    print(i,end=" ")