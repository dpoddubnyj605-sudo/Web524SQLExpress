def create_database_default(name):
    COMMAND = fr"CREATE DATABASE {name};"
    return COMMAND


def create_table_products(name):
    COMMAND = fr"""CREATE TABLE {name}
                (ProductId int PRIMARY KEY,
                ProductName nvarchar(50),
                Price money);"""
    return COMMAND


def insert_data_products(name):
    COMMAND = fr'''INSERT INTO {name} (ProductId, ProductName, Price)
                VALUES
                (1, 'Desktop Computer', 800),
                (2, 'Laptop', 1200),
                (3, 'Tablet', 200),
                (4, 'Monitor', 350),
                (5, 'Printer', 150)'''
    return COMMAND

def insert_data(table, columns, data):
    COMMAND = fr'''INSERT INTO {table} {columns}
                VALUES
                {data}'''
    return COMMAND

def get_all_data(name):
    COMMAND = fr"""SELECT * FROM {name}"""
    return COMMAND
