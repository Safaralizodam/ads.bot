from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from database.ads_repo import delete_ad, get_user_ads, update_price
from keyboards import cancel_kb, main_kb, my_ad_kb
from states import ChangePrice
from utils import parse_price

router = Router()


# Задание 3
@router.message(F.text == "My ads")
async def my_ads(message: Message, conn):
    ads = await get_user_ads(conn, message.from_user.id)
    if not ads:
        await message.answer("You have no ads.")
        return
    for ad in ads:
        await message.answer(
            f"{ad['title']} - {ad['price']} somoni",
            reply_markup=my_ad_kb(ad["id"]))


# Задание 4
@router.callback_query(F.data.startswith("delete_"))
async def delete(callback: CallbackQuery, conn):
    ad_id = int(callback.data.split("_")[1])
    if await delete_ad(conn, ad_id, callback.from_user.id):
        if isinstance(callback.message, Message):
            await callback.message.edit_text("The ad is deleted.")
        else:  # очень старое сообщение Telegram не даёт изменить
            await callback.message.answer("The ad is deleted.")
        await callback.answer()
    else:
        await callback.answer("This ad is already deleted.", show_alert=True)


# Задание 5
@router.callback_query(F.data.startswith("price_"))
async def ask_price(callback: CallbackQuery, state: FSMContext):
    ad_id = int(callback.data.split("_")[1])
    await state.set_state(ChangePrice.price)
    await state.update_data(ad_id=ad_id)
    await callback.message.answer("New price in somoni?", reply_markup=cancel_kb)
    await callback.answer()


@router.message(ChangePrice.price)
async def save_price(message: Message, state: FSMContext, conn):
    price = parse_price(message.text)
    if price is None:
        await message.answer("Please write a number, for example 250.")
        return
    data = await state.get_data()
    changed = await update_price(conn, data["ad_id"], message.from_user.id, price)
    await state.clear()
    text = "The price is changed." if changed else "This ad is already deleted."
    await message.answer(text, reply_markup=main_kb)
