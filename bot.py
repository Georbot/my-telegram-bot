import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from dotenv import load_dotenv
import asyncio

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
ADMIN_LINK = "https://t.me/dovidka_Ukraine"

bot = Bot(token=TOKEN)
dp = Dispatcher()


# --------- КНОПКИ ---------
def menu():
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="ДЛЯ 3СУ", callback_data="3su")],
        [InlineKeyboardButton(text="Відстрочка", callback_data="group2")],
        [InlineKeyboardButton(text="Виїзд за кордон", callback_data="exit")],
        [InlineKeyboardButton(text="Зв’язок з адміністратором", url=ADMIN_LINK)]
    ])
    return kb


# --------- ОБРОБНИКИ ---------

@dp.message(CommandStart())
async def start(message: types.Message):
    await message.answer(
        "👋 Вітаю! Оберіть категорію нижче:",
        reply_markup=menu()
    )


@dp.callback_query(lambda c: c.data in ["3su", "group2", "exit"])
async def on_click(callback: types.CallbackQuery):
    if callback.data == "3su":
        text = "Робимо другу групу інвалідності безстроково по передоплаті (на вас або на члена сімʼї)."

    elif callback.data == "group2":
        text = "Робимо другу групу інвалідності безстроково по передоплаті (на вас або на члена сімʼї)."

    elif callback.data == "exit":
        text = (
            "Інформація щодо виїзду за кордон змінюється тому\n"
            "для актуальних даних звертайтесь до адміністратора 👇\n\n"
            f"{ADMIN_LINK}"
        )

    await callback.message.answer(text)
    await callback.answer()


# --------- СТАРТ БОТА ---------

async def main():
    print("BOT IS RUNNING...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())