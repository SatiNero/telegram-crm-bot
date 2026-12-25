from src.database import engine
from src.models import Base


print("Создаю таблицы...")
Base.metadata.create_all(bind=engine)
print("✅ Таблицы успешно созданы!")