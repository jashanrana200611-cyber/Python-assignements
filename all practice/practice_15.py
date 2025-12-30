list=[1,4,9,16,25,36,49,64,81,100] #taking x as 25
x = 25
for el in list:
    if el == x:
        print("Element found",el)
        break
    else:
        print("Element not found")
print("search completed")