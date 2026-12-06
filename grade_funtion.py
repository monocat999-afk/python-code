def avg(a,b,c):
    return (a+b+c)/3
def grade(avg):
    if avg >= 90:
         print("A")
    elif avg >= 80:
        print("B")
    elif avg >= 70:
        print("C")
    elif avg < 70:
        print("F")
    else:
        print("ERROR")

a = int(input("enter math score"))
b = int(input("enter eng score"))
c = int(input("enter sci score"))

avg = avg(a,b,c)
print(avg)
grade(avg)
