АВТОТЕСТЫ API AVITO (qa-internship)

ТРЕБОВАНИЯ
  - Python 3.9+
  - pip

УСТАНОВКА

  git clone <your-repo-url>
  cd avito-api-tests
  pip install -r requirements.txt

ЗАПУСК ТЕСТОВ

  # Все тесты
  pytest tests/ -v

  # Только позитивные
  pytest tests/ -m positive

  # Только негативные
  pytest tests/ -m negative

  # Только E2E
  pytest tests/test_e2e.py

  # С отчетом Allure
  pytest tests/ --alluredir=allure-results
  allure serve allure-results

ЛИНТЕРЫ И ФОРМАТТЕРЫ

  black tests/ --check
  isort tests/ --check-only
  flake8 tests/

КОНФИГУРАЦИОННЫЕ ФАЙЛЫ

  - pytest.ini : маркеры positive, negative, corner
  - .flake8    : игнорирование E501
  - .isort.cfg : профиль black

ПРИМЕЧАНИЯ

  - sellerId генерируется автоматически в диапазоне 111111–999999
  - Тесты независимы: создают свои данные и удаляют их после себя
  - На общем стенде данные могут меняться другими пользователями,
    поэтому тесты не полагаются на заранее существующие записи