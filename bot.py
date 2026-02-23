import os
import yt_dlp
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, CommandHandler, filters, ContextTypes

# ====== TOKEN ======
TOKEN = "8288223019:AAFdh6_PplqNdfnXg9HiZQTDdDnPL9TYIrs"

# ====== PAPKA ======
DOWNLOAD_FOLDER = "downloads"
os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)

# ====== FFMPEG MANZIL (SENDA SHU) ======
FFMPEG_PATH = r"C:\Users\smart-tech\Downloads\ffmpeg-8.0.1-full_build\ffmpeg-8.0.1-full_build\bin"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Salom 👋\n\n"
        "YouTube link yuboring 🎥\n"
        "Men sizga:\n"
        "🎬 Video\n"
        "🎵 MP3\n"
        "yuboraman 🚀"
    )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()

    # Matn ichidan linkni topish
    words = text.split()
    url = None
    for w in words:
        if "youtube.com" in w or "youtu.be" in w:
            url = w
            break

    if not url:
        await update.message.reply_text("❗ Faqat YouTube link yuboring.")
        return

    await update.message.reply_text("⏳ Yuklanmoqda...")

    try:
        # VIDEO
        video_opts = {
            'outtmpl': f'{DOWNLOAD_FOLDER}/%(title)s.%(ext)s',
            'format': 'bestvideo+bestaudio/best',
            'merge_output_format': 'mp4',
            'ffmpeg_location': FFMPEG_PATH
        }

        with yt_dlp.YoutubeDL(video_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            video_file = ydl.prepare_filename(info)

        await update.message.reply_video(video=open(video_file, 'rb'))

        # AUDIO (MP3)
        audio_opts = {
            'outtmpl': f'{DOWNLOAD_FOLDER}/%(title)s.%(ext)s',
            'format': 'bestaudio/best',
            'ffmpeg_location': FFMPEG_PATH,
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }]
        }

        with yt_dlp.YoutubeDL(audio_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            audio_file = ydl.prepare_filename(info)
            audio_file = os.path.splitext(audio_file)[0] + ".mp3"

        await update.message.reply_audio(audio=open(audio_file, 'rb'))

        await update.message.reply_text("✅ Tayyor!")

    except Exception as e:
        print("XATO:", e)
        await update.message.reply_text("❌ Xatolik yuz berdi.")


# ====== APP ======
app = (
    ApplicationBuilder()
    .token(TOKEN)
    .connect_timeout(60)
    .read_timeout(60)
    .write_timeout(60)
    .pool_timeout(60)
    .build()
)

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

print("🚀 YouTube Music Bot ishga tushdi...")
app.run_polling()