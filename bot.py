from telegram.ext import Application, CommandHandler
from dotenv import load_dotenv
import os
import requests
import logging
from io import BytesIO
from telegram import InputFile

load_dotenv()

# logging
logging.basicConfig(
    format="%(asctime)s - %(message)s",
    level=logging.INFO,
    filename="anzz bot.log",
)

# Menonaktifkan logging dari httpx
logging.getLogger("httpx").setLevel(logging.WARNING)

# /start
async def start(update, context):
    user = update.effective_user
    logging.info(f"User {user.first_name} ({user.id}) menggunakan /start")
    await update.message.reply_text("Haii! Aku adalah Anzz Bot\ncara penggunaan ketik /help\nBy: RafDev")
    
# /start
async def help(update, context):
    user = update.effective_user
    logging.info(f"User {user.first_name} ({user.id}) menggunakan /help")
    await update.message.reply_text("Contoh penggunaan:\n1). /tiktok <link_tiktok>\n2). /instagram <link_instagram>\n3). /youtube <link_youtube>\n4). /ytmusic <link_youtube_music>\n5). /chatgpt <ketikan apa aja>\n6). /deepseek <ketikan apa aja>\n7). /ai_image <ketikan apa aja>\n8). /chord <masukan chord apa yang diinginkan>\nUntuk mau tau developer, silakan follow ig : @apiww.izz")

# /tiktok
async def download_tiktok(update, context):
    user = update.effective_user
    if not context.args:
        logging.info(f"User {user.first_name} ({user.id}) menggunakan /tiktok")
        await update.message.reply_text("Silakan berikan link TikTok yang ingin diunduh.")
        return

    user_link = context.args[0]
    await update.message.reply_text("Tunggu bentar ya...")

    logging.info(f"User {user.first_name} ({user.id}) menggunakan /tiktok dengan link: {user_link}")
    url = f"https://api.ryzendesu.vip/api/downloader/ttdl?url={user_link}"

    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        await update.message.reply_video(video=data["data"]["data"]["play"], caption="Bot by RafDev\nIG : @apiww.izz")
    else:
        logging.error(f"Error saat mengunduh TikTok: {response.status_code}")
        await update.message.reply_text("Gagal mendapatkan data dari API.")


# /instagram
async def download_instagram(update, context):
    user = update.effective_user
    if not context.args:
        logging.info(f"User {user.first_name} ({user.id}) menggunakan /instagram")
        await update.message.reply_text("Silakan berikan link Instagram yang ingin diunduh.")
        return
    
    user_link = context.args[0]
    await update.message.reply_text("Tunggu bentar ya...")

    logging.info(f"User {user.first_name} ({user.id}) menggunakan /instagram dengan link: {user_link}")
    url = f"https://api.ryzendesu.vip/api/downloader/igdl?url={user_link}"

    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        await update.message.reply_video(video=data["data"][0]["url"], caption="Bot by RafDev\nIG : @apiww.izz")
    else:
        logging.error(f"Error saat mengunduh Instagram: {response.status_code}")
        await update.message.reply_text("Gagal mendapatkan data dari API.")
        
# /instagramLink
async def link_instagram(update, context):
    user = update.effective_user
    if not context.args:
        logging.info(f"User {user.first_name} ({user.id}) menggunakan /instagram")
        await update.message.reply_text("Silakan berikan link Instagram yang ingin diunduh.")
        return
    
    user_link = context.args[0]
    await update.message.reply_text("Tunggu bentar ya...")

    logging.info(f"User {user.first_name} ({user.id}) menggunakan /instagram dengan link: {user_link}")
    url = f"https://api.ryzendesu.vip/api/downloader/igdl?url={user_link}"

    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        linkPhoto = data["data"][0]["url"]
        await update.message.reply_text(linkPhoto)
    else:
        logging.error(f"Error saat mengunduh Instagram: {response.status_code}")
        await update.message.reply_text("Gagal mendapatkan data dari API.")

# /youtube
async def download_youtube(update, context):
    user = update.effective_user
    if not context.args:
        logging.info(f"User {user.first_name} ({user.id}) menggunakan /youtube")
        await update.message.reply_text("Silakan berikan link YouTube yang ingin diunduh.")
        return
    
    user_link = context.args[0]
    await update.message.reply_text("Tunggu bentar ya...")
    logging.info(f"User {user.first_name} ({user.id}) menggunakan /youtube dengan link: {user_link}")

    url = f"https://api.ryzendesu.vip/api/downloader/ytmp4?url={user_link}"

    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        await update.message.reply_video(video=data["url"], caption="Bot by RafDev\nIG : @apiww.izz")
    else:
        logging.error(f"Error saat mengunduh YouTube: {response.status_code}")
        await update.message.reply_text("Gagal mendapatkan data dari API.")

# /ytmusic
async def download_ytmusic(update, context):
    user = update.effective_user
    if not context.args:
        logging.info(f"User {user.first_name} ({user.id}) menggunakan /ytmusic")
        await update.message.reply_text("Silakan berikan link YouTube Music yang ingin diunduh.")
        return

    user_link = context.args[0]
    await update.message.reply_text("Tunggu bentar ya...")

    url = f"https://api.ryzendesu.vip/api/downloader/ytmp3?url={user_link}"
    logging.info(f"User {user.first_name} ({user.id}) menggunakan /ytmusic dengan link: {user_link}")
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        await update.message.reply_audio(audio=data["url"], caption="Bot by RafDev\nIG : @apiww.izz")
    else:
        logging.error(f"Error saat mengunduh YouTube Music: {response.status_code}")
        await update.message.reply_text("Gagal mendapatkan data dari API.")

# /videy
async def download_videyco(update, context):
    user = update.effective_user
    if not context.args:
        logging.info(f"User {user.first_name} ({user.id}) menggunakan /videyco")
        await update.message.reply_text("Silakan berikan link videy.co yang ingin diunduh.")
        return

    user_link = context.args[0]
    await update.message.reply_text("Tunggu bentar ya...")

    url = f"https://api.ryzendesu.vip/api/downloader/videy?url={user_link}"

    logging.info(f"User {user.first_name} ({user.id}) menggunakan /videyco dengan link: {user_link}")
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        await update.message.reply_video(video=data["directUrl"], caption="Bot by RafDev\nIG : @apiww.izz")
    else:
        logging.error(f"Error saat mengunduh videyco: {response.status_code}")
        await update.message.reply_text("Gagal mendapatkan data dari API.")
        
# /chatgpt
async def chatgpt(update, context):
    user = update.effective_user
    if not context.args:
        logging.info(f"User {user.first_name} ({user.id}) menggunakan /chatgpt")
        await update.message.reply_text("Silakan berikan teks yang ingin ditanyakan ke ChatGPT.")
        return

    user_text = " ".join(context.args)
    await update.message.reply_text("Tunggu bentar ya...")

    url = f"https://api.ryzendesu.vip/api/ai/chatgpt?text={user_text}"
    logging.info(f"User {user.first_name} ({user.id}) menggunakan /chatgpt dengan teks: {user_text}")
    
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        await update.message.reply_text(data["result"])
    else:
        logging.error(f"Error saat menghubungi ChatGPT: {response.status_code}")
        await update.message.reply_text("Gagal mendapatkan respons dari ChatGPT.")
        
# /deepseek
async def deepseek(update, context):
    user = update.effective_user
    if not context.args:
        logging.info(f"User {user.first_name} ({user.id}) menggunakan /deepseek")
        await update.message.reply_text("Silakan berikan teks yang ingin ditanyakan ke DeepSeek.")
        return

    user_text = " ".join(context.args)
    await update.message.reply_text("Tunggu bentar ya...")

    url = f"https://api.ryzendesu.vip/api/ai/deepseek?text={user_text}"
    logging.info(f"User {user.first_name} ({user.id}) menggunakan /chatgpt dengan teks: {user_text}")
    
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        await update.message.reply_text(data["answer"])
    else:
        logging.error(f"Error saat menghubungi DeepSeek: {response.status_code}")
        await update.message.reply_text("Gagal mendapatkan respons dari DeepSeek.")
        
# /ai image gemini
async def ai_image_gemini(update, context):
    user = update.effective_user
    if not context.args:
        logging.info(f"User {user.first_name} ({user.id}) menggunakan /ai_image")
        await update.message.reply_text("Silakan berikan teks yang ingin ditanyakan ke AI Image Gemini.")
        return

    user_text = " ".join(context.args)
    await update.message.reply_text("Tunggu bentar ya...")

    url = f"https://api.ryzendesu.vip/api/ai/image/gemini?text={user_text}&url=https%3A%2F%2Fi.pinimg.com%2Foriginals%2F21%2Fab%2F03%2F21ab03131cf34907c6512bc042359067.jpg"
    logging.info(f"User {user.first_name} ({user.id}) menggunakan /ai_image dengan teks: {user_text}")
    
    response = requests.get(url)

    if response.status_code == 200:
        # data = response.text()
        image_bytes = BytesIO(response.content)
        image_bytes.name = "ai_image_gemini.jpg"  # Set nama file untuk InputFile
        await update.message.reply_photo(photo=InputFile(image_bytes))
    else:
        logging.error(f"Error saat menghubungi Ai Image Gemini: {response.status_code}")
        await update.message.reply_text("Gagal mendapatkan respons dari AI Image Gemini.")
        
# /chord
async def chord(update, context):
    user = update.effective_user
    if not context.args:
        logging.info(f"User {user.first_name} ({user.id}) menggunakan /chord")
        await update.message.reply_text("Silakan berikan teks yang ingin ditanyakan ke Chord Gitar.")
        return

    user_text = " ".join(context.args)
    await update.message.reply_text("Tunggu bentar ya...")

    url = f"https://api.ryzumi.vip/api/search/chord?query={user_text}"
    logging.info(f"User {user.first_name} ({user.id}) menggunakan /chord dengan teks: {user_text}")
    
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        result = f"Judul : {data['title']}\n\n{data['chord']}"
        await update.message.reply_text(result)
    else:
        logging.error(f"Error saat menghubungi DeepSeek: {response.status_code}")
        await update.message.reply_text("Gagal mendapatkan respons dari Chord Gitar.")


# error handler
async def error_handler(update, context):
    logging.error(f"Error terjadi karena {context.error}",exc_info=True)
    await update.message.reply_text("Terjadi kesalahan. Silakan coba lagi nanti.")

    if update:
        try:
            await update.message.reply_text("Terjadi kesalahan pada bot. Silakan coba lagi nanti.")
        except Exception as e:
            logging.error(f"Error saat mengirim pesan kesalahan: {e}")

if __name__ == '__main__':
    print("Menjalankan bot...")
    application = Application.builder().token(os.getenv("TOKEN")).build()

    # Daftar handler untuk perintah
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help))
    application.add_handler(CommandHandler("tiktok", download_tiktok))
    application.add_handler(CommandHandler("instagram", download_instagram))
    application.add_handler(CommandHandler("linkig", link_instagram))
    application.add_handler(CommandHandler("youtube", download_youtube))
    application.add_handler(CommandHandler("ytmusic", download_ytmusic))
    application.add_handler(CommandHandler("videyco", download_videyco))
    application.add_handler(CommandHandler("chatgpt", chatgpt))
    application.add_handler(CommandHandler("deepseek", deepseek))
    application.add_handler(CommandHandler("ai_image", ai_image_gemini))
    application.add_handler(CommandHandler("chord", chord))

    # Jalankan bot
    print("Bot sudah berjalan...")
    # error handler
    application.add_error_handler(error_handler)
    application.run_polling()