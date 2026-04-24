from config.db_config import get_connection;

conn = get_connection();
cursor = conn.cursor(dictionary=True)


def insertEmployee(name,salary):
    query = "INSERT INTO employees(emp_name,emp_salary) VALUES(%s, %s)"
    cursor.execute(query, (name,salary))
    conn.commit()

def insertMultipleEmployees(emps):
    query = "INSERT INTO employees(emp_name,emp_salary) VALUES(%s, %s)"
    cursor.executemany(query,emps)
    print("Last Row ID: ",cursor.lastrowid)
    conn.commit()

def selectAllEmps():
    query = "SELECT * FROM employees"
    cursor.execute(query)
    result = cursor.fetchall()
    print(result)


def selectEmpWithId(emp_id):
    query = "SELECT * FROM employees where emp_id=%s";
    cursor.execute(query,(emp_id,))
    print(cursor.fetchone())

def updateRow():
    query = "UPDATE employees set emp_name='Prinsh Bagade', emp_salary='40000' WHERE emp_id =10  "
    cursor.execute(query)
    conn.commit()
    print("rowcount", cursor.rowcount)

# insertEmployee("Prince Baagde", 10000)

# insertEmployee("Nandani Baagde", 10000)

emps = [("Prince Bagade", 10000), ("Chandraprakashs Baagde", 10000), ("Nandani Bagade", 90000)]

# insertMultipleEmployees(emps)

selectAllEmps()
# selectEmpWithId(11)
# updateRow()

conn.close()