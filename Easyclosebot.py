import os
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

# Ambil token dari Railway Variables
TOKEN = os.getenv("8294963118:AAH5LFF7yn8fUhBNUpwerOMLKkwt5M2-GT4")


# Rumus debit
def hitung_debit(h):
    C = 1.42440
    return C * (h ** 2.5)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Halo 👋\n"
        "Masukkan tinggi air (meter)\n"
        "Contoh: 0.25"
    )


async def hitung(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        h = float(update.message.text)
        Q = hitung_debit(h)

        await update.message.reply_text(
            f"Tinggi air: {h} m\n"
            f"Debit: {Q:.5f} m³/s"
        )

    except:
        await update.message.reply_text("Masukkan angka yang benar ❌")


def main():
    if not TOKEN:
        raise ValueError("TOKEN belum diset di Railway Variables!")

    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, hitung))

    print("Bot debit air aktif 🚀")
    app.run_polling()


if __name__ == "__main__":
    main()
