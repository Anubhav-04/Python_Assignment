#  Write a code to check if the key "city" exists in the dictionary {'name': 'Alice', 'city': 'Paris'}.

emp = {
    'name': 'Alice',
    'city' : 'Paris'
}

if 'city' in emp.keys():
    print("Key is present")
else:
    print("key not found")


