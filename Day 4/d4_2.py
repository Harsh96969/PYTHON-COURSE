
from datetime import datetime


class ComplianceTesting:

    company_name = "ABC Technologies Pvt Ltd"

    def __init__(self, product, product_type, model,
                 serial_no, quantity, lab_name,
                 test_type, lab_cost, transport_cost,
                 additional_cost, submission_date,
                 expected_date):

        self.product = product
        self.product_type = product_type
        self.model = model
        self.serial_no = serial_no
        self.quantity = quantity
        self.lab_name = lab_name
        self.test_type = test_type
        self.lab_cost = lab_cost
        self.transport_cost = transport_cost
        self.additional_cost = additional_cost
        self.submission_date = submission_date
        self.expected_date = expected_date

        self.status = "Submitted"
        self.result = "Pending"

    def total_cost(self):
        return (
            self.lab_cost
            + self.transport_cost
            + self.additional_cost
        )

    def update_status(self, status, result):
        self.status = status
        self.result = result

    def display(self):
        print("\n========== PRODUCT DETAILS ==========")
        print("Company:", self.company_name)
        print("Product:", self.product)
        print("Product Type:", self.product_type)
        print("Model:", self.model)
        print("Serial Number:", self.serial_no)
        print("Quantity:", self.quantity)

        print("\n========== LAB DETAILS ==============")
        print("Lab Name:", self.lab_name)
        print("Test Type:", self.test_type)
        print("Submission Date:", self.submission_date)
        print("Expected Date:", self.expected_date)

        print("\n========== COST DETAILS =============")
        print("Lab Cost: Rs.", self.lab_cost)
        print("Transport Cost: Rs.", self.transport_cost)
        print("Additional Cost: Rs.", self.additional_cost)
        print("Total Cost: Rs.", self.total_cost())

        print("\n========== TESTING STATUS ===========")
        print("Status:", self.status)
        print("Result:", self.result)

    def write_log(self):

        with open("compliance_log.txt", "a",
                  encoding="utf-8") as file:

            file.write("\n" + "=" * 55 + "\n")
            file.write("PRODUCT COMPLIANCE TESTING LOG\n")
            file.write("=" * 55 + "\n")

            file.write(f"Company: {self.company_name}\n")
            file.write(f"Product: {self.product}\n")
            file.write(f"Product Type: {self.product_type}\n")
            file.write(f"Model: {self.model}\n")
            file.write(f"Serial Number: {self.serial_no}\n")
            file.write(f"Quantity: {self.quantity}\n")

            file.write(f"Laboratory: {self.lab_name}\n")
            file.write(f"Test Type: {self.test_type}\n")

            file.write(
                f"Submission Date: {self.submission_date}\n"
            )
            file.write(
                f"Expected Completion: {self.expected_date}\n"
            )

            file.write(f"Lab Cost: Rs. {self.lab_cost}\n")
            file.write(
                f"Transport Cost: Rs. {self.transport_cost}\n"
            )
            file.write(
                f"Additional Cost: Rs. {self.additional_cost}\n"
            )

            file.write(
                f"TOTAL COST: Rs. {self.total_cost():.2f}\n"
            )

            file.write(f"Status: {self.status}\n")
            file.write(f"Result: {self.result}\n")

            file.write(
                f"Record Created: {datetime.now()}\n"
            )

            file.write("=" * 55 + "\n")


# Main program

print("PRODUCT COMPLIANCE TESTING MANAGEMENT")
print("--------------------------------------")

n = int(input("Enter number of products: "))

products = []

for i in range(n):

    print(f"\nEnter Product {i + 1} Details")

    product = input("Product Name: ")
    product_type = input("Product Type: ")
    model = input("Model Number: ")
    serial_no = input("Serial Number: ")
    quantity = int(input("Quantity: "))

    lab_name = input("Third Party Lab Name: ")
    test_type = input("Compliance Test Type: ")

    lab_cost = float(input("Lab Testing Cost: "))
    transport_cost = float(input("Transport Cost: "))
    additional_cost = float(input("Additional Cost: "))

    submission_date = input("Submission Date (DD-MM-YYYY): ")
    expected_date = input("Expected Completion Date (DD-MM-YYYY): ")

    # Dynamic object creation

    obj = ComplianceTesting(
        product,
        product_type,
        model,
        serial_no,
        quantity,
        lab_name,
        test_type,
        lab_cost,
        transport_cost,
        additional_cost,
        submission_date,
        expected_date
    )

    products.append(obj)

    # Save record into log file

    obj.write_log()

    print("\nProduct record saved successfully!")


# Display all product records

print("\n\n========== ALL PRODUCT RECORDS ==========")

for obj in products:
    obj.display()

print("\nAll records saved in compliance_log1.txt")
