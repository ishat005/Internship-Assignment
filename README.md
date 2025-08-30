# SQL Server Database Connection Project

This project demonstrates how to connect to a SQL Server database using Python and pyodbc, and includes sample data output.

## Project Structure

```
internship_assignment/
├── main.py                           # Main Python script for database connection
├── requirements.txt                  # Python dependencies
├── top_10_expensive_products.csv     # Sample output data
└── README.md                         # This file
```

## Prerequisites

- Python 3.7 or higher
- SQL Server (local or remote)
- ODBC Driver 17 for SQL Server (usually installed with SQL Server)

## Installation

1. **Clone or download the project**
   ```bash
   cd internship_assignment
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

Before running the project, update the connection parameters in `main.py`:

```python
server = 'YOUR_SERVER_NAME'       # e.g., 'localhost' or 'DESKTOP-1234\\SQLEXPRESS'
database = 'YOUR_DATABASE_NAME'   # e.g., 'TestDB'
username = 'YOUR_USERNAME'        # e.g., 'sa' (if using SQL authentication)
password = 'YOUR_PASSWORD'        # your SQL password
```

## Running the Project

Execute the main script:

```bash
python main.py
```

## Expected Output

If the connection is successful, you should see:
```
Connection to SQL Server was successful!
```

If there's an error, you'll see an error message with details about what went wrong.

## Sample Data

The `top_10_expensive_products.csv` file contains sample data showing the top 10 most expensive products with their names and list prices.

## Troubleshooting

### Common Issues

1. **Import Error**: If you get "import pyodbc cannot be resolved"
   ```bash
   pip install pyodbc
   ```

2. **Connection Failed**: Check your server name, database name, and credentials

3. **Driver Not Found**: Install ODBC Driver 17 for SQL Server from Microsoft's website

### Connection String Formats

- **Windows Authentication**: Remove `UID` and `PWD` parameters
- **SQL Server Authentication**: Use the format shown in main.py
- **Named Instance**: Use format like `SERVERNAME\\INSTANCENAME`

## Dependencies

- `pyodbc==5.2.0` - Python ODBC bridge for database connectivity