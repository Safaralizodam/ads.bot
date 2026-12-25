from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    KeyboardButton,
    ReplyKeyboardMarkup,
)

main_kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="New ad"), KeyboardButton(text="All ads")],
        [KeyboardButton(text="My ads"), KeyboardButton(text="Search")],
    ],
    resize_keyboard=True,
)

cancel_kb = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text="Cancel")]],
    resize_keyboard=True,
)


def ads_kb(ads):

    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(
            text=f"{ad['title']} - {ad['price']} somoni",
            callback_data=f"ad_{ad['id']}",
        )]
        for ad in ads
    ])


def my_ad_kb(ad_id):

    return InlineKeyboardMarkup(inline_keyboard=[[
        InlineKeyboardButton(text="Delete", callback_data=f"delete_{ad_id}"),
        InlineKeyboardButton(text="Change price", callback_data=f"price_{ad_id}"),
    ]])
