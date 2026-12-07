#error handling
'''a=int(input("Value a "))
b=int(input("Value b "))
try:
    print(a/b)
except:
    print("0 is invalid")
else:
    print("Executed")
finally:
    print("......Done......")'''

#Handle ValueError.
'''try:
    a=int(input("Value a "))
    b=int(input("Value b "))
    print
except ValueError:
    print("Give Integer")
else:
    print("Done")'''

#Handle IndexError.
'''try:
    a=[1,2,3,4,5]
    b=int(input("Enter a valid index number "))
    print(a[b])
except IndexError:
    print("out of boundary index value")
else:
    print("Done")'''

#Handle KeyError.
'''a={"name":"venkat","age":24,"course":"python"}
print(a)
try:
    k=input("enter a key ")
    print(a[k])
except KeyError:
    print("Enter a valid key in above")
else:
    print("succesfull")'''
#typeError
'''a=1
b="Hello"
try:
    print(a+b)
except TypeError:
    print("Wrong operation Due to different Datatype")'''
    
#FileNotFoundError
file=input("enter a file with extension ")
try:
    with open(file,"r") as f:
        print(f.read())
except FileNotFoundError:
    print("Unable to find or Doesn't Exist")
else:
    print("Successfull")




















   
