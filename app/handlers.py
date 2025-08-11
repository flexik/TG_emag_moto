# здесь хранятся обработчики
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart

router = Router()  #Создаем класс Router


@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer('Добро пожаловать в магазин мотоэкипировки!')
