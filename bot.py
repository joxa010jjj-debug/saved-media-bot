from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes
)

import yt_dlp
import os

TOKEN = "8757194586:AAGXB9x1-VF_bKXAxw4CWQlsJk7mhJu_WF4"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "😎 Link tashla:\nInstagram / YouTube / TikTok / Pinterest"
    )

async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = update.message.text

    sites = [
        "instagram.com",
        "youtube.com",
        "youtu.be",
        "tiktok.com",
        "pin.it",
        "pinterest.com"
    ]

    if any(site in text for site in sites):

        msg = await update.message.reply_text("📥 Yuklanmoqda...")

        try:

            if os.path.exists("video.mp4"):
                os.remove("video.mp4")

            ydl_opts = {
                'format': 'mp4',
                'outtmpl': 'video.mp4',
                'quiet': True
            }

            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([text])

            await update.message.reply_video(
                video=open("video.mp4", "rb")
            )

            await msg.delete()

        except Exception as e:
            await update.message.reply_text(f"❌ Xato:\n{e}")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT, handle))

print("😎 Bot ishga tushdi")

app.run_polling()