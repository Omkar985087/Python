def fun(): 
    try:
        l=[1,5,6,7]
        i=int(input("enter the index "))
        print(l[i])
        return 1
    except:
        print("some error occured")

    finally:
        print("executed")

x=fun()
print(x)