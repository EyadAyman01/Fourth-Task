contacts = {
    "Eyad": "01091599616",
    "Ahmed": "01236588700",
    "Mohamed": "01215628684"
}
print("Names in the contact book:")
for name in contacts.keys():
    print(name)
search_name = input("\nEnter a name to search for: ")
if search_name in contacts:
    print(f"Phone number for {search_name}: {contacts[search_name]}")
else:
    print(f"{search_name} not found in the contact book.")
students = [
    {"name": "Mohamed", "grades": [85, 90, 88]},
    {"name": "Ahmed", "grades": [78, 82, 79]},
    {"name": "Eyad", "grades": [92, 95, 93]}
]
for student in students:
    name = student["name"]
    grades = student["grades"]
    average = sum(grades) / len(grades)
    print(f"{name}: Average grade = {average:.2f}")
