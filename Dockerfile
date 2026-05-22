# Базовый образ Питона
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Рабочая директория внутри контейнера
WORKDIR /team_finder_app

# Установка
COPY requirements.txt .
RUN pip install --upgrade pip && pip install -r requirements.txt

# Копируем исходники проекта
COPY . .

#старт
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]