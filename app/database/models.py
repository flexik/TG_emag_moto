# моделируем структуру БД
from curses import echo
import os
from unicodedata import category
import sqlite3  # мб не нужно

from sqlalchemy import String, BigInteger, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, DeclarativeBase
from sqlalchemy.ext.asyncio import AsyncAttrs, async_sessionmaker, create_async_engine
from dotenv import load_dotenv

load_dotenv()

# echo - чтобы действия логировались в терминале / в url - путь до БД / создаем БД и подуключение к ней
engine = create_async_engine(url=os.getenv("DB_URL"), echo=True)

# создаем асинхронную сессию , чтобы мы могли вносить изменения в БД / указываем к какой БД нужно установить сессию
async_session = async_sessionmaker(engine)

# создаем класс для управления всеми другими таблицами
class Base(AsyncAttrs, DeclarativeBase):
    pass

# таблица пользователей
class User(Base):
    __tablename__ = 'users'
    
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)   
    tg_id = mapped_column(BigInteger)
    
# таблица категорий
class Category(Base):
    __tablename__ = 'categories'
    
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(25))
    
# таблица продуктов
class Item(Base):
    __tablename__ = 'items'
    
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    category: Mapped[int] = mapped_column(ForeignKey('categories.id'))
    name: Mapped[str] = mapped_column(String(100))
    description: Mapped[str] = mapped_column(String(1024))
    price: Mapped[int]
    
    
    
# делаем так чтобы все таблицы создались  
async def async_main():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    
    

