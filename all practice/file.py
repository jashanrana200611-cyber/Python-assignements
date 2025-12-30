
#to create a file 
#with open("practice_17.txt","w")as f:
  #  f.write("hi everyone\nwe are lerning File I/O\n")
   # f.write("Using java\nI like to code in java\n")
 
# we need to replace the java to python 
with open("practice_17.txt","r") as f:
    data = f.read()
new_data=data.replace("java","Python")
print(new_data)

with open("practice_17.txt","w") as f:
    f.write(new_data)
