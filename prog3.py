import json

dictionary = {"Віхров": ["Дмитро", "Олексійович", 2005],
              "Мехтієва": ["Сюзанна", "Євгенівна", 2006],
              "Сидоренко": ["Олег", "Сергійович", 2007],
              "Коваленко": ["Марія", "Ігорівна", 2008],
              "Шевченко": ["Тарас", "Григорович", 1814],
              "Мельник": ["Оксана", "Василівна", 2009],
              "Бондаренко": ["Андрій", "Олександрович", 2010],
              "Ткаченко": ["Юлія", "Миколаївна", 2011],
              "Кравченко": ["Дмитро", "Ігорович", 2012],
              "Лисенко": ["Наталія", "Петрівна", 2013]
              }

with open("dictionary.json", "w", encoding="utf-8") as f:
    json.dump(dictionary, f, ensure_ascii=False, indent=4)

print("Дані записано у файл")


with open("dictionary.json", "r", encoding="utf-8") as f:
    data = json.load(f)

print("Прочатині дані")

for surname, info in data.items():
    name, patronymic, year = info
    print(f"{surname} {name} {patronymic}, {year} р.н.")
