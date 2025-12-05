#LIST
#Append operation
List1=['Apple','Orange']
print(List1)
print("Appending pineapple to the list")
List1.append('pineapple')
print(List1)
print("-----------------------------------------------------------------------------")
#Extend operation
List2=["Tomato", "Potato"]
print(List2)
print("Extending the List2 with List1 Elements")
List2.extend(List1)
print(List2)
print("-----------------------------------------------------------------------------")
#pop Operation
print(List1)
print("poping the First element  From the List1")
List1.pop(0)
print(List1)
print("-----------------------------------------------------------------------------")
#insert Operation
List3=["Doctor","Pilot"]
print(List3)
print("Inserting Engineer to the List3 in the middle place")
List3.insert(1,'Engineer')
print(List3)
print("-----------------------------------------------------------------------------")
#Remove operation
print("Removing Pilot from the List3")
List3.remove('Pilot')
print(List3)
print("-----------------------------------------------------------------------------")
#Clear operation
print(List2)
print("Clearing the values in the list2")
List2.clear()
print(List2)
print("-----------------------------------------------------------------------------")
#index operation
print(List1)
print("Finding the index value of element")
print(List1.index('pineapple'))
print("-----------------------------------------------------------------------------")
#Count operation
List4=['c','c++','python','java','c']
print(List4)
print("Counting the NUmber of C element present in  the List4")
print(List4.count('c'))
print("-----------------------------------------------------------------------------")
#sort Operation
List5=[1,3,4,2,5,8,9,0,7,10]
print(List5)
print("Sorting the List values in ascending order")
List5.sort()
print(List5)
print("-----------------------------------------------------------------------------")
#Reverse OPerATION
print("Printing the Sorted list in reverse order")
List5.reverse()
print(List5)
print("-----------------------------------------------------------------------------")
#delete operartion
print(List1)
print("Deleting the List1")
del(List1)
print("-----------------------------------------------------------------------------")
#copy Operation
print(List3)
List6=List3.copy()
print("Copying the elements from list3 to list6")
print(List6)
