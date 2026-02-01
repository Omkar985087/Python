def avg(a,b):
    print((a+b)/2)

a=5
b=6

avg(a,b)
def average(*numbers):
    sum=0
    for i in numbers:
        sum=sum+i

    return sum/len(numbers)
    
c=average(5,6)
print(c)