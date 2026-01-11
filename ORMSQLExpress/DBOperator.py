import os

import pyodbc
from dotenv import load_dotenv


class ConnectDB:
    @classmethod
    def connect_to_db(cls, driver, server, database, user, password):
        ConnectionString = f"""DRIVER={driver};
                            SERVER={server};
                            DATABASE={database};
                            UID={user};
                            PWD={password};"""
        try:
            conn = pyodbc.connect(ConnectionString)
            conn.autocommit = True
        except pyodbc.ProgrammingError as ex:
            print(ex)
            return None
        else:
            return conn


class MSSQLOperator:
    def __init__(self, conn_obj, database_name):
        self.conn = conn_obj
        self.cursor = self.conn.cursor()
        self.database_name = database_name

    def create_database(self, database_name):
        SQL_QUERY = fr'CREATE DATABASE {database_name};'
        return self.execute_query_conn(SQL_QUERY)

    def drop_database(self, database_name):
        SQL_QUERY = fr'DROP DATABASE {database_name};'
        return self.execute_query_conn(SQL_QUERY)

    def create_table(self, table_name, **columns):
        columns_with_types = ', '.join([f'{col} {dtype}' for col, dtype in columns.items()])
        SQL_QUERY = f'CREATE TABLE {table_name} ({columns_with_types})'
        return self.execute_query_cursor(SQL_QUERY)

    def drop_table(self, table_name):
        SQL_QUERY = fr'DROP TABLE {table_name}'
        return self.execute_query_conn(SQL_QUERY)



    def execute_query_conn(self, SQL_QUERY):
        try:
            self.conn.execute(SQL_QUERY)
        except pyodbc.Error as ex:
            print(ex)
            return False
        else:
            print(f'Запрос успешно выполнен')
            return True

    def execute_query_cursor(self, SQL_QUERY):
        try:
            self.cursor.execute(SQL_QUERY)
        except pyodbc.Error as ex:
            print(ex)
            return False
        else:
            print(f'Запрос успешно выполнен')
            return True


if __name__ == '__main__':
    load_dotenv()
    DRIVER = os.getenv('MS_SQL_DRIVER')
    SERVER = os.getenv('MS_SQL_SERVER')
    DATABASE = 'EmployersVacancies'
    PAD_DATABASE = os.getenv('MS_SQL_PAD_DATABASE')
    USER = os.getenv('MS_SQL_USER')
    PASSWORD = os.getenv('MS_SQL_KEY')

    # pad_conn = ConnectDB.connect_to_db(DRIVER, SERVER, PAD_DATABASE, USER, PASSWORD)
    # pad_db_operator = MSSQLOperator(pad_conn, PAD_DATABASE)
    # pad_db_operator.create_database(DATABASE)
    # pad_db_operator.drop_database(DATABASE)
    # pad_conn.close()

    main_conn = ConnectDB.connect_to_db(DRIVER, SERVER, DATABASE, USER, PASSWORD)
    main_db_operator = MSSQLOperator(main_conn, DATABASE)
    main_db_operator.drop_table('Vacancies')
    main_db_operator.drop_table('Employers')
    main_db_operator.create_table('Employers',
                                  id='INT PRIMARY KEY',
                                  employer_name='NVARCHAR(200) NOT NULL',
                                  employer_url='NVARCHAR(200)')
    main_db_operator.create_table('Vacancies',
                                  id='INT PRIMARY KEY',
                                  city='NVARCHAR(200)',
                                  name='NVARCHAR(200)',
                                  url='NVARCHAR(200)',
                                  salary_from='MONEY',
                                  salary_to='MONEY',
                                  employer_id='INT REFERENCES Employers(id)')

    main_conn.close()
