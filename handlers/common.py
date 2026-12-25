from aiogram import F, Router
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from database.ads_repo import count_ads
from database.users_repo import add_user, count_users
from keyboards import main_kb

router = Router()


@router.message(CommandStart())
async def start(message: Message, state: FSMContext, conn):
    await state.clear()
    await add_user(conn, message.from_user.id, message.from_user.full_name)
    await message.answer("Hello! Choose an action.", reply_markup=main_kb)


@router.message(F.text == "Cancel")
async def cancel(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("Cancelled.", reply_markup=main_kb)


# Задание 1
@router.message(Command("about"))
async def about(message: Message):
    await message.answer("Ads bot. Buy and sell things in your city.")


# Задание 2
@router.message(Command("stats"))
async def stats(message: Message, conn):
    users = await count_users(conn)
    ads = await count_ads(conn)
    await message.answer(f"Users: {users}\nAds: {ads}")
