import csv
'''with open("Student.csv","w",newline="") as f:
    a=csv.writer(f)
    a.writerow(["ID","Name","Course"])
    a.writerow([1,"venkat","Python"])
    a.writerow([2,"Ravi","Java"])
    a.writerow([3,"Kumar","SQL"])'''
'''with open("Student.csv","r") as f:
    a=csv.reader(f)
    for i in a:
        print(i)'''

'''with open("Student.csv","a",newline="") as f:
    a=csv.writer(f)
    a.writerow([4,"Arun","Django"])'''

'''data = [
    [5, "Priya", "Python"],
    [6, "Kiran", "Java"],
    [7, "Arun", "SQL"]
    ]
with open("Student.csv","a",newline="") as f:
    a=csv.writer(f)
    a.writerows(data)'''
#display the column
'''with open("Student.csv","r") as f:
    a=csv.reader(f)
    for i in a:
        print(i[1])'''
#display using condition 
'''with open("Student.csv","r") as f:
    a=csv.reader(f)
    for i in a:
        if i[2]=="Python":
            print(i[1])'''

#skiping the heading using next()
'''with open("Student.csv","r") as f:
    a=csv.reader(f)
    next(a)#skips heading
    count=0
    for i in a:
        count+=1
    print(count)'''

#counting using dict
with open("Student.csv","r") as f:
    a=csv.reader(f)
    next(a)
    d={}
    temp=[]
    for i in a:
        temp.append(i[2])
    for j in temp:
        d[j]=d.get(j,0)+1
    print(d)
        












    
