import os
from dotenv import load_dotenv
import pyodbc

import SQLQueries

load_dotenv()

DRIVER = os.getenv('MS_SQL_DRIVER')
SERVER = os.getenv('MS_SQL_SERVER')
PAD_DATABASE = os.getenv('MS_SQL_PAD_DATABASE')
DATABASE = os.getenv('MS_SQL_DATABASE')
USER = os.getenv('MS_SQL_USER')
PASSWORD = os.getenv('MS_SQL_KEY')

"""
Simple Connection
"""
# connection_string = f"""DRIVER={{SQL Server}};
#                         SERVER={SERVER};
#                         DATABASE={PAD_DATABASE};
#                         Trusted_Connection=yes"""
#                         # UID={USER};
#                         # PWD={PASSWORD}"""

"""
SecureConnection
"""

connection_string = f"""DRIVER={DRIVER};
                        SERVER={SERVER};
                        DATABASE={PAD_DATABASE};
                        UID={USER};
                        PWD={PASSWORD};
                        Trusted_Connection=yes"""  # опционально

# created_db = 'Products'
# conn = pyodbc.connect(connection_string)
# conn.autocommit = True
#
# try:
#     SQL_Query = SQLQueries.create_database_default(created_db)
#     conn.execute(SQL_Query)
# except pyodbc.ProgrammingError as ex:
#     print(ex)
# else:
#     print(f'Database {created_db} Created')
# finally:
#     conn.close()


# conn = pyodbc.connect(connection_string)
# conn.autocommit = True
# cursor = conn.cursor()
# active_db_name = 'Products'
# table_name = 'Products'
#
# try:
#     SQL_QUERY = SQLQueries.create_table_products(table_name)
#     cursor.execute(fr'USE {active_db_name};')
#     cursor.execute(SQL_QUERY)
# except pyodbc.ProgrammingError as ex:
#     print(ex)
# else:
#     print(f'Table {table_name} Created')
# finally:
#     conn.close()
#
# conn = pyodbc.connect(connection_string)
# conn.autocommit = True
# cursor = conn.cursor()
# active_db_name = 'Products'
# table_name = 'Products'
# try:
#     SQL_QUERY = SQLQueries.insert_data_products(table_name)
#     cursor.execute(fr'USE {active_db_name};')
#     cursor.execute(SQL_QUERY)
# except pyodbc.ProgrammingError as ex:
#     print(ex)
# except pyodbc.IntegrityError as ex:
#     print(ex)
# else:
#     print(f'Data in {table_name} Inserted')
# finally:
#     conn.close()
#
# conn = pyodbc.connect(connection_string)
# conn.autocommit = True
# cursor = conn.cursor()
# active_db_name = 'Products'
# table_name = 'Products'
# all_data = [(6, 'Desktop Computer', 800),
#             (7, 'Laptop', 1200),
#             (8, 'Tablet', 200),
#             (9, 'Monitor', 350),
#             (10, 'Printer', 150)]
#
# try:
#     SQL_QUERY = SQLQueries.insert_data_products(table_name)
#     cursor.execute(fr'USE {active_db_name};')
#     for data in all_data:
#         cursor.execute(SQLQueries.insert_data(table_name, '(ProductId, ProductName, Price)', data))
#     # for i in range(11, len(all_data) + 11):
#     #     row = (i, all_data[i-11][1], all_data[i-11][2])
#     #     print(row)
#     #     cursor.execute(SQLQueries.insert_data(table_name, '(ProductId, ProductName, Price)', row))
# except pyodbc.ProgrammingError as ex:
#     print(ex)
# except pyodbc.IntegrityError as ex:
#     print(ex)
# else:
#     print(f'Data in {table_name} Inserted')
# finally:
#     conn.close()
#
conn = pyodbc.connect(connection_string)
conn.autocommit = True
cursor = conn.cursor()
active_db_name = 'Products'
table_name = 'Products'
data_list = []

try:
    SQL_QUERY = SQLQueries.get_all_data(table_name)
    cursor.execute(fr"USE {active_db_name};")
    result = cursor.execute(SQL_QUERY)
except pyodbc.ProgrammingError as ex:
    print(ex)
else:
    # for i in range(10):
    #     row = result.fetchone()
    #     if not row:
    #         break
    #     print(row)
    # data = result.fetchmany(3)
    records = result.fetchall()
    # print(data)
    for record in records:
        data_dict = {'ProductId': record.ProductId, 'ProductName': record.ProductName, 'Price': float(record.Price)}
        data_list.append(data_dict)
finally:
    conn.close()

print(data_list)
for data in data_list:
    print(data)
