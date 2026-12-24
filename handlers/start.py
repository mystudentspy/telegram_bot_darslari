from aiogram import types, filters, Router
rt = Router()
@rt.message(filters.Command("start"))
async def start_hand(msg: types.Message):
    await msg.answer("botga xush kelibsiz")
    await msg.answer("nima yotdan kerak")
