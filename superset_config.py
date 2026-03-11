import os

# Настройки подключения к базе данных
SQLALCHEMY_DATABASE_URI = 'postgresql://beeline_user:beeline_password@postgres:5432/beeline_db'

# Настройки безопасности
SECRET_KEY = os.environ.get('SUPERSET_SECRET_KEY', 'your-secret-key-here-change-in-production')

# Настройки для продакшена
ROW_LIMIT = 5000
SUPERSET_WORKERS = 4

# Отключаем кэш (так как Redis не настроен)
CACHE_CONFIG = {
    'CACHE_TYPE': 'null'
}

# Настройки для работы с PostgreSQL
SQLALCHEMY_TRACK_MODIFICATIONS = False
SQLALCHEMY_ENGINE_OPTIONS = {
    'pool_size': 10,
    'pool_recycle': 3600,
    'pool_pre_ping': True,
}