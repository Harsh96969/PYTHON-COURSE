class employee:
    company = "Cisco"

    def __init__(self, name, DOB, blood_group):
        self.name = name
        self.DOB = DOB
        self.blood_group = blood_group

    def display(self):
        print("\n--- Employee Details ---")
        print("Company:", self.company)
        print("Name:", self.name)
        print("DOB:", self.DOB)
        print("blood group:", self.blood_group)


# Get number of employees
n = int(input("How many employees? "))

# Dynamic object creation
employees = []

for i in range(n):
    print("\nEnter Employee", i + 1, "Details")

    name = input("Enter Name: ")
    DOB = input("Enter DOB: ")
    blood_group = input("Enter Blood Group: ")

    obj = employee(name, DOB, blood_group)
    employees.append(obj)

    print("Employee", i + 1, "added successfully.")

# Display all employee details
for obj in employees:
    obj.display()