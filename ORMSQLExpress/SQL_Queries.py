def fill_employers(table_name, data_to_fill):
    QUERY = f"""INSERT INTO {table_name} (id, employer_name, employer_url)
                VALUES
                ({data_to_fill['id']},
                '{data_to_fill['employer_name']}',
                '{data_to_fill['employer_url']}')"""
    return QUERY


def fill_vacancies(table_name, data_to_fill):
    QUERY = f"""INSERT INTO {table_name} (id, city, name, url, salary_from, salary_to, employer_id)
                VALUES
                ({data_to_fill['id']},
                '{data_to_fill['city']}',
                '{data_to_fill['name']}',
                '{data_to_fill['url']}',
                {data_to_fill['salary_from']},
                {data_to_fill['salary_to']},
                {data_to_fill['employer_id']})"""
    return QUERY
