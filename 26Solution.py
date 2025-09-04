# Write a code to create a list, a tuple, and a dictionary, and print them all.

list1 = [ i for i in range(1,6) ]
print("List of Numbers :- ",list1)

id = [empid for empid in range(101,110)]
empid = tuple(id)
print("Tuple of emp ids :- ",empid)
names = ['Bob','Alice','Jhon','Dexter','Joy','Mary','Ruby','Alicent','Rose']
details = { x:y for x,y in zip(id,names) }
print("Dictionary of ids and names:- ")
print(details)