employee = {
    "name": "Ahmed",
    "age": 25,
    "salary": 50000,
    "department": "IT"
}
print (employee["age"])
employee["age"]=26
print (employee["age"])

employee["city"] = "Lahore"

print(employee)
employee.pop("age")
print(employee)
employee["country"]="pakistan"
employee["experience"]=2
employee.pop("department")
print(employee)
