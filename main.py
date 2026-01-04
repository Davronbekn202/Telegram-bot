from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# Start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hello! I'm your bot 🤖")

# Help command
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Send /start to begin.")

app = ApplicationBuilder().token("8571049598:AAFX88JQJ7DRpOJGZ2ksB6935C4UGOCfJ3A").build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("help", help_command))

print("Bot is running...")
app.run_polling()
