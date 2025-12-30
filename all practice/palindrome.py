list1=[1,2,1]
list2=[1,2,3]
copy_list1=list1.copy()
copy_list2=list2.copy()
copy_list1.reverse()
copy_list2.reverse()
if list1==copy_list1:
    print("The list1 is a palindrome")
else:
    print("The list1 is not a palindrome")
if list2==copy_list2:
    print("The list2 is a palindrome") 
else:
    print("The list2 is not a palindrome") 
