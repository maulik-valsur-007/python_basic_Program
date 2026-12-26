#local and global variable
def myfunction():
    a=1
    a+=1
    print(a)
myfunction()
#print(a)#error not available
a = 1
def myfunction():
    b=2
    print("a=",a)
    print("b=",b)
myfunction()
print(a)
#print(b)


