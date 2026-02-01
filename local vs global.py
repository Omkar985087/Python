x=4
print(x)

def hello():
    x=5

    print(x)
    print(f"the local x is {x}")
    print("hello omkar")

print(f"the global x is {x}")
hello()

x=6
print(f"the global x is {x}")

x=10

def function():
    global x
    x=4
    y=5
    print(y)

function()

print(x)
