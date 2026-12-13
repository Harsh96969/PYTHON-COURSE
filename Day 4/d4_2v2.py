
from datetime import datetime


class Vendor:

    def __init__(self, vendor_id, vendor_name,
                 location, contact):

        self.vendor_id = vendor_id
        self.vendor_name = vendor_name
        self.location = location
        self.contact = contact
        self.products = []

    def display_vendor(self):

        print("\nVendor ID:", self.vendor_id)
        print("Vendor Name:", self.vendor_name)
        print("Location:", self.location)
        print("Contact:", self.contact)


class ComplianceTesting:

    company_name = "ABC Technologies Pvt Ltd"

    def __init__(self, test_id, product, product_type,
                 model, serial_no, quantity, vendor,
                 test_type, lab_cost, transport_cost,
                 additional_cost, submission_date):

        self.test_id = test_id
        self.product = product
        self.product_type = product_type
        self.model = model
        self.serial_no = serial_no
        self.quantity = quantity

        self.vendor = vendor

        self.test_type = test_type
        self.lab_cost = lab_cost
        self.transport_cost = transport_cost
        self.additional_cost = additional_cost

        self.submission_date = submission_date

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

        print("\n-----------------------------")
        print("Testing ID:", self.test_id)
        print("Product:", self.product)
        print("Product Type:", self.product_type)
        print("Model:", self.model)
        print("Serial Number:", self.serial_no)
        print("Quantity:", self.quantity)

        print("Vendor:", self.vendor.vendor_name)
        print("Test Type:", self.test_type)

        print("Lab Cost:", self.lab_cost)
        print("Transport Cost:", self.transport_cost)
        print("Additional Cost:", self.additional_cost)

        print("Total Cost:", self.total_cost())

        print("Submission Date:", self.submission_date)
        print("Status:", self.status)
        print("Result:", self.result)

    def write_log(self):

        with open("compliance_log1.txt", "a",
                  encoding="utf-8") as file:

            file.write("\n" + "=" * 60 + "\n")
            file.write("PRODUCT COMPLIANCE TESTING LOG\n")
            file.write("=" * 60 + "\n")

            file.write(f"Company: {self.company_name}\n")

            file.write(f"Testing ID: {self.test_id}\n")
            file.write(f"Vendor ID: {self.vendor.vendor_id}\n")
            file.write(f"Vendor Name: {self.vendor.vendor_name}\n")
            file.write(f"Vendor Location: {self.vendor.location}\n")

            file.write(f"Product: {self.product}\n")
            file.write(f"Product Type: {self.product_type}\n")
            file.write(f"Model: {self.model}\n")
            file.write(f"Serial Number: {self.serial_no}\n")
            file.write(f"Quantity: {self.quantity}\n")

            file.write(f"Test Type: {self.test_type}\n")

            file.write(f"Lab Cost: Rs. {self.lab_cost}\n")
            file.write(
                f"Transport Cost: Rs. {self.transport_cost}\n"
            )
            file.write(
                f"Additional Cost: Rs. {self.additional_cost}\n"
            )

            file.write(
                f"Total Cost: Rs. {self.total_cost():.2f}\n"
            )

            file.write(f"Submission Date: {self.submission_date}\n")
            file.write(f"Status: {self.status}\n")
            file.write(f"Result: {self.result}\n")

            file.write(f"Record Created: {datetime.now()}\n")
            file.write("=" * 60 + "\n")


# Main program

vendors = {}
all_tests = []

vendor_count = int(input("Enter number of vendors: "))

# Register multiple vendors

for i in range(vendor_count):

    print("\nEnter Vendor Details")

    vendor_id = input("Vendor ID: ")
    vendor_name = input("Vendor Name: ")
    location = input("Vendor Location: ")
    contact = input("Contact Number: ")

    if vendor_id in vendors:
        print("Vendor ID already exists. Skipping.")
        continue

    vendor_obj = Vendor(
        vendor_id,
        vendor_name,
        location,
        contact
    )

    vendors[vendor_id] = vendor_obj

# Register products for vendors

for vendor_id, vendor_obj in vendors.items():

    count = int(input(
        f"\nHow many products sent to {vendor_obj.vendor_name}? "
    ))

    for i in range(count):

        print(f"\nEnter Product {i + 1} Details")

        test_id = input("Testing ID: ")
        product = input("Product Name: ")
        product_type = input("Product Type: ")
        model = input("Model Number: ")
        serial_no = input("Serial Number: ")
        quantity = int(input("Quantity: "))

        test_type = input("Compliance Test Type: ")

        lab_cost = float(input("Lab Cost: "))
        transport_cost = float(input("Transport Cost: "))
        additional_cost = float(input("Additional Cost: "))

        submission_date = input("Submission Date: ")

        obj = ComplianceTesting(
            test_id,
            product,
            product_type,
            model,
            serial_no,
            quantity,
            vendor_obj,
            test_type,
            lab_cost,
            transport_cost,
            additional_cost,
            submission_date
        )

        vendor_obj.products.append(obj)
        all_tests.append(obj)

        obj.write_log()

        print("Product record saved successfully!")


# Display vendor-wise records

print("\n========== VENDOR WISE REPORT ==========")

for vendor_obj in vendors.values():

    vendor_obj.display_vendor()

    for obj in vendor_obj.products:
        obj.display()


# Overall cost summary

total_expense = sum(
    obj.total_cost() for obj in all_tests
)

print("\n========== COMPANY SUMMARY ==========")
print("Total Vendors:", len(vendors))
print("Total Product Testing Records:", len(all_tests))
print("Total Testing Expense: Rs.", total_expense)

print("\nAll records saved in compliance_log.txt")
