from pyrogram import Client, filters
from pytgcalls import PyTgCalls
from pytgcalls.types.input_stream import AudioPiped
from gtts import gTTS
import os

API_ID = 123456
API_HASH = "e62c399663de4721efb786f7cfc64022"
BOT_TOKEN = "8527948749:AAFVcg_vFgLKyw-o7uHnT2ruyB0oSk-oobo"

app = Client("vc_tts_bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)
call = PyTgCalls(app)

# 🔹 START
@app.on_message(filters.command("start"))
async def start(client, message):
    await message.reply("🤖 VC TTS BOT READY\nUse /madara text")

# 🔹 JOIN VC
@app.on_message(filters.command("join"))
async def join_vc(client, message):
    await call.join_group_call(
        message.chat.id,
        AudioPiped("silence.mp3")
    )
    await message.reply("🎤 Joined VC")

# 🔹 LEAVE VC
@app.on_message(filters.command("leave"))
async def leave_vc(client, message):
    await call.leave_group_call(message.chat.id)
    await message.reply("❌ Left VC")

# 🔹 TTS PLAY
@app.on_message(filters.command("madara"))
async def tts(client, message):
    if len(message.command) < 2:
        return await message.reply("Text do 😑")

    text = message.text.split(None, 1)[1]

    file = "tts.mp3"
    tts = gTTS(text=text, lang="hi")
    tts.save(file)

    await call.join_group_call(
        message.chat.id,
        AudioPiped(file)
    )

    await message.reply("🔊 Playing in VC")

# 🔹 START BOT
app.start()
call.start()
print("🔥 VC TTS Bot Running...")
app.idle()
