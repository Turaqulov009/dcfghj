dict1=dict()
dict2={"ism":"Aziz","familya":"Turaqulov","yosh":16,"fan":"IT"}
print(dict1)

foy=input("kalit kiriting:  ")
print(dict2.get(foy))

print(dict2.pop("familya"))

print(dict2.items())

for i in dict2:
    print(i)
