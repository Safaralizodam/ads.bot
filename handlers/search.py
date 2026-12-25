from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from database.ads_repo import search_ads
from keyboards import ads_kb, cancel_kb, main_kb
from states import Search

router = Router()


# Задание 6
@router.message(F.text == "Search")
async def ask_word(message: Message, state: FSMContext):
    await state.set_state(Search.word)
    await message.answer("What are you looking for?", reply_markup=cancel_kb)


@router.message(Search.word, F.text)
async def show_results(message: Message, state: FSMContext, conn):
    ads = await search_ads(conn, message.text)
    await state.clear()
    await message.answer(f"Found: {len(ads)}", reply_markup=main_kb)
    if ads:
        await message.answer("Results:", reply_markup=ads_kb(ads))
