from aiogram import F, Router
from aiogram.types import CallbackQuery, Message

from database.ads_repo import get_ad, get_all_ads
from keyboards import ads_kb

router = Router()


@router.message(F.text == "All ads")
async def all_ads(message: Message, conn):
    ads = await get_all_ads(conn)
    if not ads:
        await message.answer("There are no ads yet.")
        return
    await message.answer("All ads:", reply_markup=ads_kb(ads))


@router.callback_query(F.data.startswith("ad_"))
async def show_ad(callback: CallbackQuery, conn):
    ad = await get_ad(conn, int(callback.data.split("_")[1]))
    if ad is None:
        await callback.answer("This ad is already deleted.", show_alert=True)
        return
    await callback.message.answer_photo(
        ad["photo"], caption=f"{ad['title']} - {ad['price']} somoni")
    await callback.answer()
