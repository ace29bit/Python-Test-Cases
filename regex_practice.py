#Find All Digits
import re 
# a="Python123 is fun456"
# print(re.findall(r"\d",a))
#Find Numbers
# a="I have 25 apples, 100 mangoes and 5 bananas"
# print(re.findall(r"\d+",a))
#Find Vowels
# a="Python Programming"
# print(re.findall(r"[aeiou,AEIOU]",a))
#Find Numbers
# A="I have 25 apples, 100 mangoes and 5 bananas"
# print(re.findall(r"\d+",A))

#Find Uppercase Letters
# a="PyTHon Is FUN"
# print(re.findall(r"[A-Z]",a))

#Find Words
# a="Python is easy to learn"
# print(re.findall(r"\w+",a))

#Find Spaces
# a="I love Python Programming"
# print(re.findall(r"\s",a))

#Find Words Ending with ing
# a="I am learning coding and playing cricket"
# print(re.findall(r"\w+ing",a))

#Find Words Starting with Capital Letters
# a="Venkat is Learning Python From Durga"
# print(re.findall(r"[A-Z]\w+",a))

#Find Words Starting with Python
# a="Python is easy. PythonProgramming is interesting. Java is different."
# print(re.findall(r"Python\w+",a))

#Remove Special Characters
# a="Hello@123 #Python! Programming$"
# print(re.findall(r"[A-Z,a-z,0-9 ]+",a))

#Replace Spaces
# a="Python is very easy"
# print(re.sub(r"\s","-",a))

#Split Using Multiple Delimiters
# a="apple,banana;orange mango"
# print(re.split(r"[,:; ]",a))

#Find Words Containing Numbers
# a="abc123 hello45 python2026 test"
# print(re.findall(r"\w+\d+",a))

#Find Words Having Exactly 5 Characters
# a="apple mango grape kiwi orange"
# print(re.findall(r"\b\w{5}\b",a))

#Find Repeated Digits
# a="12233344445555"
# print(re.findall(r"(\d)\1+",a))

#Replace Multiple Spaces
# a="Python     is    very       easy"
# print(re.sub(r"\s+"," ",a))

#Extract Email Addresses
# a="Contact venkat@gmail.com and durga123@yahoo.com"
# add=re.findall(r"\b\w+@\w+.com\b",a)
# print(add)

#Find Words Starting and Ending with the Same Letter
# a="level radar apple civic banana"
#print(re.findall(r"\b(\w)(\w*\1)\b", a))
#or using finditer
# result=[i.group() for i in re.finditer(r"\b(\w)(\w*\1)\b",a)]
# print(result)

#Remove All Vowels
#Given "Python Programming", remove all vowels.
# a="Python Programming"
# print(re.sub(r"[aeiou,AEIOU]","",a))

#Extract Dates
#Given "Today is 07-12-2026 and tomorrow is 08-12-2026", extract dates in DD-MM-YYYY format.
# a="Today is 07-12-2026 and tomorrow is 08-12-2026"
# print(re.findall(r"\d+-\d+-\d+",a))

a="level radar apple civic banana"
print(re.findall(r"\b(\w)\w*\1\b",a))

















