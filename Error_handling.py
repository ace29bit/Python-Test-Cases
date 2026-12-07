#error handling
#syntax error
''''for i in range(10)
print(i)'''

#runtime error
'''a=int(input("value a "))
b=int(input("value b "))
print(a//b)'''#10//0->zero division error

#logical error
'''a=10
b=20
print(a-b)
if a>b:
    print("true")'''#logical error cannot be shown

#exception handling
while True:
    try:
        a=int(input("a value: "))
        b=int(input("b value: "))
        print(a//b)
    except:
        print("Error raised")
    else:
        print("No error")
    finally:
        print("Program Ends.....")
    
