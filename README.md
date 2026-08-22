## Должен быть
- Docker
- Python 3.8+
- Chrome-браузер (для Selenium)

## Запуск приложения
1. Клонируем репозиторий
2. В корне выполнем: `docker-compose up -d`
3. Ждем запуска всех контейнеров
4. Открываем в браузере `http://localhost:8080`

## Запуск с PostgreSQL
1. В файле `docker-compose.yml` меняем сервис `mysql` на `postgres`
2. Обновляем переменные окружения:
   SPRING_DATASOURCE_URL=jdbc:postgresql://postgres:5432/app
   SPRING_DATASOURCE_DRIVER_CLASS_NAME=org.postgresql.Driver
3. Запускаем: `docker-compose up -d`

## Установка и запуск автотестов
1. Создаем виртуальное окружение:  
   `python -m venv venv`
2. Активируем его
3. Установливаем зависимости:  
   `pip install -r requirements.txt`
4. Запускаем тесты:  
   `pytest -v --alluredir=allure-results`
5. Сгенерируем Allure-отчёт:  
   `allure generate allure-results -o allure-report --clean`  
   `allure open allure-report`

## Результаты
- Тесты покрывают позитивные и негативные сценарии для обоих 
способов оплаты: «Купить» (дебетовая карта) и «Купить в кредит»