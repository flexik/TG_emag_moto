from unicodedata import name
import os
import asyncio
from aiogram import Bot, Dispatcher
from dotenv import load_dotenv

from app.handlers import router

async def main():
    load_dotenv()
    bot = Bot(token=os.getenv('TG_TOKEN'))  #создаем объект бота из класса Бот, инициализируем подключение к боту
    dp = Dispatcher()    #создаем диспетчер, который занимается обработкой запросов
    dp.include_router(router)
    await dp.start_polling(bot)  #используя диспетчер создаем бот
    
    
if __name__ == '__main__':
    asyncio.run(main())
