from aiogram import Router, types
from aiogram.filters import Command
from app.infra.redis import get_redis
from app.core.jwt import decode_and_validate
from app.tasks.llm_tasks import llm_request

router = Router()

@router.message(Command("token"))
async def save_token(message: types.Message):
    token = message.text.split(" ", 1)[1]

    redis = await get_redis()   # ← FIX
    await redis.set(f"token:{message.from_user.id}", token)

    await message.answer("Токен сохранён")


@router.message()
async def handle_message(message: types.Message):
    redis = await get_redis()   # ← FIX

    token = await redis.get(f"token:{message.from_user.id}")

    if not token:
        await message.answer("Сначала отправь /token <JWT>")
        return

    try:
        decode_and_validate(token.decode())
    except Exception:
        await message.answer("Токен невалиден")
        return

    llm_request.delay(message.chat.id, message.text)

    await message.answer("Запрос принят")
