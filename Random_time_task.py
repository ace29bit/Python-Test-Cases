import random
import time
i=1
while True:
    a=random.randint(1,10)
    print(a)
    time.sleep(2)
    if i==10:
        break
    i+=1
