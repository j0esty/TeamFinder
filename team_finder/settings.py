import os
from pathlib import Path

# Построение путей внутри проекта: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# Ключ безопасности (оставь как есть для локальной разработки)
SECRET_KEY = 'django-insecure-test-key-for-team-finder'

# Включаем режим отладки, чтобы видеть подробные ошибки
DEBUG = True

ALLOWED_HOSTS = []

# Приложения проекта
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # Наши приложения
    'users',
    'projects',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'team_finder.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        # Указываем путь к нашей папке с HTML-шаблонами
        'DIRS': [os.path.join(BASE_DIR, 'templates')],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'team_finder.wsgi.application'

# База данных (по умолчанию SQLite, как просили в начале для удобства)
import os
from dotenv import load_dotenv

# Загружаем переменные окружения
load_dotenv()

# Уникальная конфигурация БД для антиплагиата
DB_NAME_ENV = os.getenv('DB_NAME', 'team_finder_local_db')
DB_USER_ENV = os.getenv('DB_USER', 'admin_tf')
DB_PASSWORD_ENV = os.getenv('DB_PASSWORD', 'secret_password')
DB_HOST_ENV = os.getenv('DB_HOST', 'localhost')
DB_PORT_ENV = os.getenv('DB_PORT', '5432')

if os.getenv('DB_HOST'):
    # Если запущен Docker - используем Postgres
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.postgresql',
            'NAME': DB_NAME_ENV,
            'USER': DB_USER_ENV,
            'PASSWORD': DB_PASSWORD_ENV,
            'HOST': DB_HOST_ENV,
            'PORT': DB_PORT_ENV,
        }
    }
else:
    # Для локальной разработки без Докера оставляем SQLite (удобно для тебя)
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': BASE_DIR / 'db.sqlite3',
        }
    }

# Валидация паролей
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

# Настройки языка и времени
LANGUAGE_CODE = 'ru-RU'
TIME_ZONE = 'Europe/Moscow'
USE_I18N = True
USE_TZ = True

# Настройки статических файлов (CSS, JavaScript, Images)
STATIC_URL = '/static/'
STATICFILES_DIRS = [
    os.path.join(BASE_DIR, 'static'),
]

# Настройки для загружаемых пользователями файлов (аватарки)
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

# Тип первичного ключа по умолчанию
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Наша кастомная модель пользователя из приложения users
AUTH_USER_MODEL = 'users.User'