from aiogram import types, filters, Router
rt = Router()
@rt.message(filters.Command("mashina"))
async def start_hand(msg: types.Message):
    await msg.answer("qanday mashna kerak ")
    await msg.answer("bizda salon spark bor")
