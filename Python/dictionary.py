#dictionary
#simple dictionary
student={"name":"Pratanu","age":20,"grade":"E"}
print(student["name"])
print(student.get("age"))
print(student["age"])


#adding and removing item
student={"name":"Pratanu","age":20}
student["grade"]="E"
student["course"]="CSE"
print(student)

del student ["age"]
print(student)
print(type(student))

student={"name": "Pratanu","age":20}
print(student.keys())
print(student.values())
print(student.items())

student.update({"city":"Kolkata"})
print(student)


#nested dictionary
students={
"201":{"name": "Pratanu","age":20},
"202":{"name":"Jishu","age":20}
}
print(students["201"]["name"])
print(students["202"]["age"])
print(students)