from fastapi import FastAPI
import requests
import os
import asyncio

from services.bot import bot, dp

from api.api import user_router, weather_router

app = FastAPI(title='weather bot')
async def start_bot():
    await dp.start_polling(bot)


@app.on_event("startup")
async def startup():
    asyncio.create_task(start_bot())

app.include_router(user_router, prefix="/user", tags=["User"])
app.include_router(weather_router, prefix="/weather", tags=["Weather"])