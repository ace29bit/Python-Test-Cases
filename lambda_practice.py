it=[2,3,4,5,6]
result=map(lambda x:x**2,it)
print(list(result))

user_input = "10 20 30 40"
a=user_input.split(" ")
print(a)

b=[]
for i in a:
    b.append(int(i))
print(b)

user_input = "10 20 30 40"
num=list(map(int,user_input.split()))
st=map(str,num)
print(list(num))
print(list(st))

names = ["  alice ", "BOB", "  Charlie"]
clean=list(map(lambda x:x.strip(),names))
length=list(map(len,clean))
print(clean)

first = ["Mr.", "Ms.", "Dr."]
last = ["Sharma", "Rao", "Nair", "ExtraName"]
full=list(map(lambda a,b:f"{a}{b}",first,last))
print(full)

users = [
    {"name": "Aarav", "age": 25},
    {"name": "Diya", "age": 30},
    {"name": "Rohan", "age": 22}
]
name=map(lambda x:(x["name"],x["age"]),users)
print(*name)

first = ["Mr.", "Ms.", "Dr."]
last = ["Sharma", "Rao", "Nair", "ExtraName"]
full=list(map(lambda x,y:f"{x} {y}",first,last))
print(full)

def highest(**a):
    b=max(a.values())
    print(a.get(b))
highest(Ravi=80, Venkat=95, Arun=75)



















