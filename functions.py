def calculategmean(a,b):
    mean=(a*b)/(a+b)
    print(mean)

def isgreater(a,b):
    if(a>b):
        print("first number is greater")
    else:
        print("second number is greater") 

a=int(input("enter first number:"))
b=int(input("enter second number:"))
isgreater(a,b)
calculategmean(a,b)
c=10
d=5
isgreater(c,d)
calculategmean(c,d)