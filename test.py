#using f-strings
name=input("enter your name:")
branch=input("enter your branch:")
cgpa=float(input("enter your CGPA:"))

#printing the formatted report
print("\n-----The student report----")
print(f"name : {name}")
print(f"branch : {branch}")
print(f"CGPA: {cgpa:.2f}")