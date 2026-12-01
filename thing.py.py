n=input("name")
a=input("age")
s1=int(input("math test grade"))
s2=int(input("english test grade"))
s3=int(input("computer test grade"))
s4=int(input("science test grade"))
s5=int(input("religion test grade"))

def calculate_average(s1,s2,s3,s4,s5):
    av = (s1+s2+s3+s4+s5) / 2
    print(av,"this is your grade average")
    if av < 50:
        print("you didnt pass")
    elif av >= 50:
        print("you past")
calculate_average(s1,s2,s3,s4,s5)