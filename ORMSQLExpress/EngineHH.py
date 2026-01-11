import json

import requests


class HH:
    employers_data = []
    vacancies_emp = []

    def __init__(self, employer):
        self.employer = employer
        self.employer_dict = {}

    def get_employer(self):
        url = 'https://api.hh.ru/employers'
        params = {'text': {self.employer}, 'areas': 113, 'per_page': 20}
        response = requests.get(url, params)
        employer = response.json()
        if not employer:
            print(f'Данные не получены')
            response.close()
            return False
        elif not employer['items']:
            print(f'Нет указанных работодателей')
            response.close()
            return False
        else:
            for employer in employer['items']:
                if employer['open_vacancies'] == 0:
                    continue
                self.employer_dict = {
                    'id': employer['id'],
                    'employer_name': employer['name'],
                    'employer_url': employer['alternate_url'],
                }
                HH.employers_data.append(self.employer_dict)
            response.close()
            return HH.employers_data

    @staticmethod
    def __get_page_vacancies(employer_id, page):
        params = {
            'employer_id': employer_id,
            'area': 113,
            'per_page': 20,
            'page': page
        }
        response = requests.get('https://api.hh.ru/vacancies', params)
        data = response.content.decode()
        response.close()
        return data

    @staticmethod
    def get_vacancies(employer_id, pages):
        vacancies_emp_dicts = []
        for page in range(pages):
            vacancies_data = json.loads(HH.__get_page_vacancies(employer_id, page))
            if 'errors' in vacancies_data:
                return vacancies_data['errors'][0]['value']
            for vacancy_data in vacancies_data['items']:
                if vacancy_data['salary'] is None:
                    vacancy_data['salary'] = {}
                    vacancy_data['salary']['from'] = None
                    vacancy_data['salary']['to'] = None
                vacancy_dict = {
                    'id': vacancy_data['id'],
                    'city': vacancy_data['area']['name'],
                    'name': vacancy_data['name'],
                    'url': vacancy_data['alternate_url'],
                    'salary_from': vacancy_data['salary']['from'],
                    'salary_to': vacancy_data['salary']['to'],
                    'employer_id': vacancy_data['employer']['id']
                }
                vacancies_emp_dicts.append(vacancy_dict)
        return vacancies_emp_dicts


if __name__ == '__main__':
    hh = HH('ШИНСЕРВИС')
    emp_list = hh.get_employer()
    print(emp_list)
    vacancies = []
    for emp in emp_list:
        vacancies.append(HH.get_vacancies(emp['id'], 1))
    print(vacancies)


