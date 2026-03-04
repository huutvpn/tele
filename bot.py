from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "ISI_TOKEN_BOT_KAMU"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Welcome To BADBUD VPN STORE\n\n"
        "/menu - lihat produk\n"
        "/harga - daftar harga\n"
        "/order - cara order"
    )

async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📦 PRODUK VPN\n\n"
        "🔰 SSH Premium\n"
        "🔰 VMESS Premium\n"
        "🔰 TROJAN Premium\n"
        "🔰 ZIVPN Premium"
    )

async def harga(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "💰 DAFTAR HARGA\n\n"
        "SSH : 10K\n"
        "VMESS : 10K\n"
        "TROJAN : 10K\n"
        "ZIVPN VIP1 : 15K\n"
        "ZIVPN VIP2 : 20K\n\n"
        "BY BADBUD"
    )

async def order(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🛒 CARA ORDER\n\n"
        "1. Pilih paket\n"
        "2. Kirim pembayaran\n"
        "3. Kirim bukti\n\n"
        "WA : 083877826797"
    )

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("menu", menu))
app.add_handler(CommandHandler("harga", harga))
app.add_handler(CommandHandler("order", order))

app.run_polling()
