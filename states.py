from aiogram.fsm.state import State, StatesGroup


class NewAd(StatesGroup):
    title = State()
    price = State()
    photo = State()


class ChangePrice(StatesGroup):
    price = State()


class Search(StatesGroup):
    word = State()
