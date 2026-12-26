import sys
a=int(sys.argv[1])
b=int(sys.argv[2])
c=int(sys.argv[3])
if(a>b and a>c):
    print("The a number is maximum")
elif(b>a and b>c):
    print("the b number is maximum")
else:
    print("The c number is maximum")
