# OLX Parser

Парсер объявлений OLX для автоматического отслеживания предложений и сохранения актуальных данных в SQLite базу данных. Проект поддерживает фильтрацию, автообновление записей и удаление устаревших объявлений.

## Features

- Парсинг выдачи объявлений OLX с учетом заданных лимитов.
- Сбор детальной информации по каждому товару (название, цена, продавцы, фото, местоположение, дата).
- Сохранение и обновление данных в локальной базе данных SQLite.
- Автоматическое удаление из базы объявлений, потерявших актуальность.
- Корректная обработка дат с конвертацией в русскоязычный формат.

## Tech Stack

- Python 3.10+
- requests == 2.32.3
- beautifulsoup4 == 4.12.3

## Installation & Usage

1. Клонируйте репозиторий:
   `git clone https://github.com/xDemon238/OLX-Parser.git`
   `cd olx-parser`

2. Создайте и активируйте виртуальное окружение (опционально):
   `python -m venv .venv`
   `source .venv/bin/activate`  # Linux/macOS
   `.venv\Scripts\activate`     # Windows

3. Установите зависимости:
   `pip install -r requirements.txt`

4. Создайте файл конфигурации `settings.json` на основе примера:
   Создайте файл `settings.json` и укажите в нем параметры:
   {
       "url": "https://www.olx.ua/d/uk/elektronika/telefony-i-sredstva-svyazi/smartfony/",
       "count": 10
   }

5. Запустите парсер:
   `python main.py`

## Project Structure
```text
OLX Parser/
├── modules/
│   ├── DB.py
│   ├── date.py
│   └── soup.py
├── .gitignore
├── main.py
├── README.md
├── requirements.txt
└── settings.json.example