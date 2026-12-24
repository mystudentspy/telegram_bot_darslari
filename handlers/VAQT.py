from aiogram import types, filters, Router
import datetime
rt = Router()
@rt.message(filters.Command("soat"))
async def aks_sado_hand(msg: types.Message):
    time = msg.date + datetime.timedelta(hours=5)
    n = "o'zbekistonda soat:\n"
    n += f"{time.hour:02}:{time.minute:02}:{time.second:02}\n"
    await msg.answer(n)