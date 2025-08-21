from unicodedata import name
import os
import asyncio
from aiogram import Bot, Dispatcher
from dotenv import load_dotenv

from app.handlers import router
from app.database.models import async_main

async def main():
    load_dotenv()
    await async_main()
    bot = Bot(token=os.getenv('TG_TOKEN'))  #создаем объект бота из класса Бот, инициализируем подключение к боту
    dp = Dispatcher()    #создаем диспетчер, который занимается обработкой запросов
    dp.include_router(router)
    await dp.start_polling(bot)  #используя диспетчер создаем бот
    
    
    
if __name__ == '__main__':
    asyncio.run(main())
