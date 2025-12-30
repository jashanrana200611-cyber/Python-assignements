i = 0 #insilization
tup=(1,4,9,16,25,36,49,64,81,100)
x = 36
while i < len(tup):
 if tup[i] == x:
  print("Element found at index",i)
  break
 else:
  print("Finding...")
 i += 1 
