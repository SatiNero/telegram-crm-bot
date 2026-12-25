import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


# 2. Загружаем пароли из .env
load_dotenv()

# 3. Формируем строку подключения (DSN)
# Формат: postgresql://user:password@host:port/dbname
user = os.getenv("DB_USER")
password = os.getenv("DB_PASSWORD")
host = os.getenv("DB_HOST") # В Docker это host.docker.internal
port = os.getenv("DB_PORT")
dbname = os.getenv("DB_NAME")

# Собираем все в одну строку
db_url = f"postgresql+psycopg://{user}:{password}@{host}:{port}/{dbname}"

# 4. Создаем движок (Engine)
# echo=True заставит SQLAlchemy печатать в консоль все SQL-запросы, которые она делает. Очень полезно для обучения!
engine = create_engine(db_url, echo=False)


SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)