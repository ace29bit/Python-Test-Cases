#Write a function factorial(num) that
#returns the factorial of a number using a loop
'''def fact(n):
    if n<0 or n==1:
        return 1
    elif n>1:
        return n*fact(n-1)
print(fact(2))'''
'''
def fact(n):
    total=1
    for i in range(1,n+1):
        total*=i
    print(total)
fact(4)'''

#Write a function table(num) that prints the multiplication table from 1 to 10.
'''def table(n):
    for i in range(1,n+1):
        print(f"{n}X{i}={n*i}")
table(10)'''

#Write a function count_digits(num)
#that returns the number of digits in an integer.
'''def count_digit(num):
    dup=str(num)
    count=0
    for i in dup:
        count+=1
    return count
print (count_digit(123))'''

#Write a function reverse_num(num) that returns the reversed number
'''def reverse_num(num):
    rev=0
    while num!=0:
        d=num%10
        rev=(rev*10)+d
        num=num//10
    print(rev)
reverse_num(12345)'''

#Create count_vowels(text) that returns the number of vowels in a string.
'''def count_vowel(text):
    count=0
    for i in text.lower():
        if i in ['a','e','i','o','u']:
            count+=1
    return f"Total vowels is {count}"
print(count_vowel("Amazing"))'''

#Create remove_duplicates(items) that returns a list
#without duplicates while preserving the original order.
'''def remove_duplicates():
    dup=[1,2,3,4,6,7,1,2,3,5,3,3,8,8,8]
    unique=[]
    for i in dup:
        if i not in unique:
            unique.append(i)
    return unique
print(remove_duplicates())'''

#Create second_largest(numbers)
#that returns the second-largest distinct number without using sort() or max().
'''def second_largest(*number):
    h=0
    l=0
    for i in number:
        if i>h:
            h=i
        elif i<h:
            l=i
    print(l)
second_largest(10,50,60)'''
#Create common_items(a, b) that returns the elements present in both lists.
'''def common_items(a,b):
    c=set(a)&set(b)
    return list(c)
print(common_items([1,2,3,4,5],[3,5,6,7,8]))'''

#Create longest_word(sentence) that returns the longest word in a sentence.
'''def longest_word(sentence):
    d={}
    for i in sentence.split(" "):
        d[i]=len(i)
    for k,v in d.items():
        if v==max(d.values()):
            print(k)
longest_word("the ipl is going to started")'''
#Write total(*args) that accepts any number of numbers and returns their sum.
'''def su(*args):
    total=0
    for i in args:
        total+=i
    return total
print(su(1,2,3,4,5,6,7,8,9))'''

#Write smallest(*args) that returns the smallest number without using min().
'''def smallest(*args):
    small=None
    for i in args:
        if small==None or i<small:
            small=i
    return small
print(smallest(10,2,3,4,5,6))'''

#Write student(**kwargs) that prints all student details in the format:
def student(**kwargs):
    for k,v in kwargs.items():
        print(f"{k}: {v}")
student(name="Venkat",age=20,course="Python")






























