from EngineHH import HH
import json


class DBDataReceiver:

    def __init__(self, employers):
        self.employers = employers

    def get_employers_data(self):
        employers_data = []
        for employer in self.employers:
            employers_data.extend(HH(employer).get_employer())
        unique_employers = []
        employers_id = []
        for employer in employers_data:
            if employer['id'] not in employers_id:
                unique_employers.append(employer)
                employers_id.append(employer['id'])
        return unique_employers

    def get_vacancies_data(self, pages):
        vacancies = []
        all_employers = self.get_employers_data()
        # for i in range(len(all_employers)):
        #     vacancies.append(HH(self.employers[i]).get_vacancies(all_employers[i]['id'], pages))

        for employer in all_employers:
            vacancies.append(HH(employer).get_vacancies(employer['id'], pages))
        vacancies = DBDataReceiver.normalize_vacancies(vacancies)
        vacancies = DBDataReceiver.normalize_salary(vacancies)
        return vacancies

    @staticmethod
    def normalize_vacancies(vacancies):
        all_vacancies = []
        for vacancy_emp in vacancies:
            all_vacancies.extend(vacancy_emp)
        return all_vacancies

    @staticmethod
    def normalize_salary(normalized_vacancies):
        for vacancy in normalized_vacancies:
            if vacancy['salary_from'] is None:
                vacancy['salary_from'] = 0
            if vacancy['salary_to'] is None:
                vacancy['salary_to'] = 0
        return normalized_vacancies

    @staticmethod
    def save_data_to_json(filename, data):
        with open(f'{filename}.json', 'w', encoding='utf-8') as fp:
            json.dump(data, fp, ensure_ascii=False, indent=2)


if __name__ == '__main__':
    employers = ['ШИНСЕРВИС', 'skyeng']
    my_data_receiver = DBDataReceiver(employers)
    my_employers = my_data_receiver.get_employers_data()
    # print(my_employers)
    my_vacancies = my_data_receiver.get_vacancies_data(pages=2)
    # print(my_vacancies)
    DBDataReceiver.save_data_to_json(r'data/employers', my_employers)
    DBDataReceiver.save_data_to_json(r'data/vacancies', my_vacancies)
