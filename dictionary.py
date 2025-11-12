# Create a dictionary to store student records
students = {
    "student1": {
        "name": "John Doe",
        "age": 16,
        "class": "SS2",
        "grade": "A",
        "email": "john.doe@example.com"
    },
    "student2": {
        "name": "Mary James",
        "age": 15,
        "class": "SS1",
        "grade": "B+",
        "email": "mary.james@example.com"
    },
    "student3": {
        "name": "David Okoro",
        "age": 17,
        "class": "SS3",
        "grade": "A-",
        "email": "david.okoro@example.com"
    }
}

# Display all student records
for key, record in students.items():
    print(f"{key}: {record}")
