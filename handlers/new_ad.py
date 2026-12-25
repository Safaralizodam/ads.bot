from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from database.ads_repo import add_ad
from database.users_repo import add_user
from keyboards import cancel_kb, main_kb
from states import NewAd
from utils import parse_price

router = Router()


@router.message(F.text == "New ad")
async def new_ad(message: Message, state: FSMContext):
    await state.set_state(NewAd.title)
    await message.answer("What are you selling?", reply_markup=cancel_kb)


@router.message(NewAd.title)
async def get_title(message: Message, state: FSMContext):
    if not message.text or len(message.text) > 100:
        await message.answer("Please write a title, up to 100 characters.")
        return
    await state.update_data(title=message.text)
    await state.set_state(NewAd.price)
    await message.answer("Price in somoni?")


@router.message(NewAd.price)
async def get_price(message: Message, state: FSMContext):
    price = parse_price(message.text)
    if price is None:
        await message.answer("Please write a number, for example 250.")
        return
    await state.update_data(price=price)
    await state.set_state(NewAd.photo)
    await message.answer("Send a photo.")


@router.message(NewAd.photo, F.photo)
async def get_photo(message: Message, state: FSMContext, conn):
    data = await state.get_data()
    user = message.from_user
    await add_user(conn, user.id, user.full_name)
    # photo[-1] это самый большой размер фото
    await add_ad(conn, user.id, data["title"], data["price"], message.photo[-1].file_id)
    await state.clear()
    await message.answer("The ad is saved.", reply_markup=main_kb)


@router.message(NewAd.photo)
async def not_a_photo(message: Message):
    await message.answer("Please send a photo.")
