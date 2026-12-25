from aiogram import Router
from aiogram.types import Message

router = Router()


@router.message()
async def other(message: Message):
    await message.answer("I don't understand. Press /start.")
