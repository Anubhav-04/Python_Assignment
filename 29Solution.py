# Write a code to combine two dictionaries into one and print the result.

person1 = {
    'name':"Alice Bordland",
    'Age':25,
    'Mobile no': 7890563342
}

emp = {
    'id':7965,
    'company':'Google',
    'Address':'Bangalore'
}
emp.update(person1)
print(emp)