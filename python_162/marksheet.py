Name=input("Enter your name=")
Rollno=input("Enter your Rollno=")

python=int(input("Enter Marks of python ="))
J2EE=int(input("Enter Marks of J2EE ="))
Project=int(input("Enter marks of Project ="))

total=python+J2EE+Project
print("Total is =",total)
per=total*100/300
print("Percentage is =",int(per))
