from dataclasses import dataclass
from environs import Env


@dataclass
class DatabaseConfig:
    name: str
    host: str
    user: str
    password: str
    port: int

@dataclass
class Config:
    db: DatabaseConfig


# Создаем экземпляр класса Env
env: Env = Env()

# Добавляем в переменные окружения данные, прочитанные из файла .env 
env.read_env()

# Создаем экземпляр класса Config и наполняем его данными из переменных окружения
config = Config(
    db=DatabaseConfig(
        name=env('DB_NAME'),
        host=env('DB_HOST'),
        user=env('DB_USER'),
        password=env('DB_PASSWORD'),
        port=env('DB_PORT')
    )
)
