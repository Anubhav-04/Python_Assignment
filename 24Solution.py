# Write a code to remove the key "age" from the dictionary {'name': 'Bob', 'age': 22, 'city': 'New York'}.

student = {
    'name': 'Bob', 
    'age': 22, 
    'city': 'New York'
}

student.pop('age')

print(student)