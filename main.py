import pyodbc
import pandas as pd
import random

# SQL Server connection parameters
server = 'DESKTOP-SVVP5JF'       
database = 'AdventureWorks2017' 

try:
    conn = pyodbc.connect(
        f'DRIVER={{ODBC Driver 17 for SQL Server}};'
        f'SERVER={server};'
        f'DATABASE={database};'
        f'Trusted_Connection=yes;'
    )
    cursor = conn.cursor()
    print("Connection to SQL Server was successful!\n")

    # 1. Show the top 10 most expensive products from the Production.Product table.
    query1 = """
        SELECT TOP 10
            Name,
            ListPrice
        FROM Production.Product
        ORDER BY ListPrice DESC;
    """

    # 2. Find the total number of employees from the HumanResources.Employee table.
    query2 = """
        SELECT COUNT(*) AS TotalEmployees
        FROM HumanResources.Employee;
    """

    # 3. Show the top 5 customers from the Sales.Customer table.
    query3 = """
        SELECT TOP 5 CustomerID, AccountNumber, StoreID, TerritoryID
        FROM Sales.Customer
        ORDER BY CustomerID ASC;
    """

    # 4. Find the total sales per year from the Sales.SalesOrderHeader table.
    query4 = """
        SELECT 
            YEAR(OrderDate) AS SalesYear,
            SUM(TotalDue) AS TotalSales
        FROM Sales.SalesOrderHeader
        GROUP BY YEAR(OrderDate)
        ORDER BY SalesYear;
    """

    # 5. List all employees who live in the city ‘Seattle’.
    query5 = """
        SELECT 
            p.FirstName,
            p.LastName,
            a.City
        FROM HumanResources.Employee e
        JOIN Person.Person p ON e.BusinessEntityID = p.BusinessEntityID
        JOIN Person.BusinessEntityAddress bea ON p.BusinessEntityID = bea.BusinessEntityID
        JOIN Person.Address a ON bea.AddressID = a.AddressID
        WHERE a.City = 'Seattle';
    """

    # Execution of the queries
    products_df = pd.read_sql(query1, conn)
    total_employees_df = pd.read_sql(query2, conn)
    customers_df = pd.read_sql(query3, conn)
    sales_df = pd.read_sql(query4, conn)
    seattle_employees_df = pd.read_sql(query5, conn)

    # Display all the results
    print("\nTop 10 Most Expensive Products:\n")
    print(products_df.to_string(index=False))

    print("\nTotal Number of Employees:\n")
    print(total_employees_df.to_string(index=False))

    print("\nTop 5 Customers:\n")
    print(customers_df.to_string(index=False))

    print("\nTotal Sales per Year:\n")
    sales_df['TotalSales'] = sales_df['TotalSales'].apply(lambda x: f"{x:,.2f}")
    print(sales_df.to_string(index=False))

    print("\nEmployees living in Seattle:\n")
    print(seattle_employees_df.to_string(index=False))


    # ------------------------------------------------------------
    # 1. Create a test table (if it doesn't already exist)
    create_table_query = """
        IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'Intern_Test')
        CREATE TABLE Intern_Test (
            ID INT PRIMARY KEY IDENTITY(1,1),
            InternName NVARCHAR(50),
            TaskName NVARCHAR(100),
            CreatedAt DATETIME DEFAULT GETDATE()
        );
    """
    cursor.execute(create_table_query)
    conn.commit()
    print("\nIntern_Test table is ready.\n")

    # ------------------------------------------------------------
    # Check if data already exists
    cursor.execute("SELECT COUNT(*) FROM Intern_Test;")
    row_count = cursor.fetchone()[0]

    if row_count == 0:
        print("Table is empty. Inserting initial data...\n")

        # 1. Insert your name and task
        insert_query = """
            INSERT INTO Intern_Test (InternName, TaskName)
            VALUES (?, ?);
        """
        cursor.execute(insert_query, ('Isha Thakur', 'Test Paper Week 3'))
        conn.commit()
        print("Inserted one record successfully.")

        # 2. Bulk insert 5 random records
        names = ["Alex", "Sam", "Priya", "John", "Meera", "Liam", "Sara"]
        tasks = ["Data Cleanup", "API Testing", "Report Generation", "Dashboard Update",
                 "SQL Optimization", "Data Migration", "Bug Fixing"]

        multiple_records = [(random.choice(names), random.choice(tasks)) for _ in range(5)]
        cursor.executemany(insert_query, multiple_records)
        conn.commit()
        print("Bulk insert completed successfully.\n")
    else:
        print(f"Table already has {row_count} record(s). Skipping new insert.\n")

    # # ------------------------------------------------------------
    # 3. Updation of one record and change of the TaskName.
    update_query = """
        UPDATE Intern_Test
        SET TaskName = 'Dashboard Update'
        WHERE ID = 6;
    """
    cursor.execute(update_query)
    conn.commit()
    print("Record with ID = 6 updated successfully.")

    # ------------------------------------------------------------
    # 4. Delete one record 
    delete_query = """
        DELETE FROM Intern_Test
        WHERE ID = 4;
    """
    cursor.execute(delete_query)
    conn.commit()
    print("One record deleted successfully.\n")

    # ------------------------------------------------------------
    # 5. Show all current records
    cursor.execute("SELECT * FROM Intern_Test;")
    rows = cursor.fetchall()
    print("Current Records in Intern_Test:")
    for row in rows:
        print(row)   


    # Section E – Python + Data Handling 
    # Save to CSV in the project folder
    csv_file = "top_10_expensive_products.csv"
    products_df.to_csv(csv_file, index=False)  # index=False to remove row numbers

    print(f"Data exported successfully to {csv_file}")

    conn.close()

except pyodbc.Error as e:
    print("Error while connecting to SQL Server:", e)
