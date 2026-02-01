dic={
    344:"omkar",
    23:"neha",
    45:"vishal"
}

print(dic[344])

info={'name':'omkar',
      'age':22,
      'eligible':True
}
print(info)
print(info["name"])
print(info.keys())
print(info.values())

for key in info.keys():
    print(f"the coresponding keys {key} is {info[key]}")