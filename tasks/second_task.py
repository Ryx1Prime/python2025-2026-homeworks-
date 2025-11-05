import re

def make_stat(filename):
    # Функция вычисляет статистику по именам за каждый год с учётом пола.
    with open(filename, encoding='cp1251') as file_site:
        file = file_site.read()
    massive_for_content = re.split(r'<h3>(\d{4})</h3>', file)
    i = 1
    stat = {}

    while i < len(massive_for_content):
        year = int(massive_for_content[i])
        names = str(massive_for_content[i + 1])
        if year not in stat:
            stat[year] = {'male':{}, 'female':{}}
        find_names = re.findall(r'<a[^>]*>([^<]+)</a>', names)
        for j in find_names:
            parts_name = j.split()
            student_name = parts_name[-1]
            male_exceptions = ["Илья", "Лёва", "Лева", "Никита"]
            female_exceptions = ["Любовь"]
            if student_name in male_exceptions:
                gender = 'm'
            elif student_name in female_exceptions:
                gender = 'f'
            elif student_name.endswith(('а', 'я')):
                gender = 'f'
            else:
                gender = 'm'
            if gender == 'm':
                stat[year]['male'][student_name] = stat[year]['male'].get(student_name,0)+1
            else:
                stat[year]['female'][student_name] = stat[year]['female'].get(student_name,0)+1
        i+=2
    return stat

def extract_years(stat):
    """
    Функция принимает на вход вычисленную статистику и выдаёт список годов,
    упорядоченный по возрастанию.
    """
    spisok_years = []
    for i in stat.keys():
        spisok_years.append(i)
    spisok_years.sort()
    for i in range(len(spisok_years)):
        spisok_years[i] = str(spisok_years[i])
    return spisok_years


def extract_general(stat):
    """
    Функция принимает на вход вычисленную статистику и выдаёт список tuple'ов
    (имя, количество) общей статистики для всех имён.
    Список должен быть отсортирован по убыванию количества.
    """
    total = {}
    for year in stat.values():
        for gen in ['male', 'female']:
            for name,count in year[gen].items():
                total[name] = total.get(name, 0) + count
    res_tuple_all = list(total.items())
    return sorted(res_tuple_all, key=lambda x:x[1], reverse=True)

def extract_general_male(stat):
    """
    Функция принимает на вход вычисленную статистику и выдаёт список tuple'ов
    (имя, количество) общей статистики для имён мальчиков.
    Список должен быть отсортирован по убыванию количества.
    """
    total_male = {}
    for year in stat.values():
        for name,count in year['male'].items():
            total_male[name] = total_male.get(name, 0) + count
    res_tuple_male = list(total_male.items())
    return sorted(res_tuple_male, key=lambda x:x[1], reverse=True)


def extract_general_female(stat):
    """
    Функция принимает на вход вычисленную статистику и выдаёт список tuple'ов
    (имя, количество) общей статистики для имён девочек.
    Список должен быть отсортирован по убыванию количества.
    """
    total_female={}
    for year in stat.values():
        for name,count in year['female'].items():
            total_female[name] = total_female.get(name, 0) + count
    res_tuple_female = list(total_female.items())
    return sorted(res_tuple_female, key=lambda x:x[1], reverse=True)

def extract_year(stat, year):
    """
    Функция принимает на вход вычисленную статистику и год.
    Результат — список tuple'ов (имя, количество) общей статистики для всех
    имён в указанном году.
    Список должен быть отсортирован по убыванию количества.
    """
    year_to_int = int(year)
    year_stat = stat[year_to_int]
    total_year_all={}
    for gen in ['male', 'female']:
        for name, count in year_stat[gen].items():
            total_year_all[name] = total_year_all.get(name, 0) + count
    res_tuple_all = list(total_year_all.items())
    return sorted(res_tuple_all, key=lambda x:x[1], reverse=True)


def extract_year_male(stat, year):
    """
    Функция принимает на вход вычисленную статистику и год.
    Результат — список tuple'ов (имя, количество) общей статистики для всех
    имён мальчиков в указанном году.
    Список должен быть отсортирован по убыванию количества.
    """
    year_to_int = int(year)
    year_stat = stat[year_to_int]
    total_year_male={}
    for name, count in year_stat['male'].items():
        total_year_male[name] = total_year_male.get(name, 0) + count
    res_tuple_male = list(total_year_male.items())
    return sorted(res_tuple_male, key=lambda x:x[1], reverse=True)


def extract_year_female(stat, year):
    """
    Функция принимает на вход вычисленную статистику и год.
    Результат — список tuple'ов (имя, количество) общей статистики для всех
    имён девочек в указанном году.
    Список должен быть отсортирован по убыванию количества.
    """
    year_to_int = int(year)
    year_stat = stat[year_to_int]
    total_year_female={}
    for name, count in year_stat['female'].items():
        total_year_female[name] = total_year_female.get(name, 0) + count
    res_tuple_female = list(total_year_female.items())
    return sorted(res_tuple_female, key=lambda x:x[1], reverse=True)


if __name__ == '__main__':
    pass






