# Task
# -------
# Create a new table - emp
#                         |->empID,empName,empDept,empPlace,empCost
# open an existing emp.csv file - read a file content line by line
#  -> split each line into multiple values
#  -> insert splitted output data into DB(Database)
#  -> commit DB
#
# create an interactive user input - read an emp dept from <STDIN>
# search input emp dept details ->fetch the matched records from <DB>
#
# -> Create a new r1.log file - append mode
# -> write empName,empDept,empCost to r1.log file - each field sep by :
# -> close the DB and file.

import sqlite3

# 1. Connect to database
conn = sqlite3.connect("employee.db")
cur = conn.cursor()

# 2. Create emp table
cur.execute("""
CREATE TABLE IF NOT EXISTS emp (
    empID INTEGER PRIMARY KEY,
    empName TEXT,
    empDept TEXT,
    empPlace TEXT,
    empCost REAL
)
""")

# 3. Read emp.csv and insert records
with open("C:\\Users\\amrit\\OneDrive\\Desktop\\training\\day 5\\emp.csv", "r") as file:

    for line in file:
        data = line.strip().split(",")

        if len(data) == 5:
            cur.execute("""
                INSERT OR IGNORE INTO emp
                (empID, empName, empDept, empPlace, empCost)
                VALUES (?, ?, ?, ?, ?)
            """, (
                int(data[0]),
                data[1],
                data[2],
                data[3],
                float(data[4])
            ))

# 4. Commit database
conn.commit()

print("Employee data inserted successfully.")

# 5. Search department repeatedly
while True:

    dept = input("\nEnter employee department (or exit): ")

    if dept.lower() == "exit":
        break

    # 6. Fetch matching records
    cur.execute(
        "SELECT * FROM emp WHERE LOWER(TRIM(empDept)) = LOWER(TRIM(?))",
        (dept,)
    )

    records = cur.fetchall()

    # 7. Open r1.log in append mode
    with open("r1.log", "a") as log:

        if records:
            print("\nEmployee Details:")

            for row in records:
                empID, empName, empDept, empPlace, empCost = row

                print(
                    empID,
                    empName,
                    empDept,
                    empPlace,
                    empCost
                )

                # Write selected fields into log
                log.write(
                    f"{empName}:{empDept}:{empCost}\n"
                )

        else:
            print("No employee records found.")

# 8. Close database
conn.close()

print("\nDatabase closed successfully.")
print("Log file closed successfully.")
