from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

# Dictionary to store notes for each user in memory
user_notes = {}

# /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    await update.message.reply_text(
        f"👋 Hi {user.full_name}! I’m your simple Note Bot 🤖.\n"
        "Send me any message and I’ll remember it as a note.\n"
        "Use /notes to see your saved notes.\n"
        "Use /help to see all commands."
    )

# /help command
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    help_text = (
        "🛠 **Available Commands:**\n"
        "/start - Start the bot\n"
        "/notes - Show all your saved notes\n"
        "/clear - Clear all your notes\n"
        "/help - Show this help message"
    )
    await update.message.reply_text(help_text)

# /notes command
async def show_notes(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    notes = user_notes.get(user_id, [])
    if notes:
        notes_text = "\n".join(f"{i+1}. {note}" for i, note in enumerate(notes))
        await update.message.reply_text(f"📝 Your notes:\n{notes_text}")
    else:
        await update.message.reply_text("❌ You have no notes yet. Send me a message to add one!")

# /clear command
async def clear_notes(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    user_notes[user_id] = []
    await update.message.reply_text("✅ All your notes have been cleared!")

# Handle text messages (save as notes)
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    note = update.message.text
    if user_id not in user_notes:
        user_notes[user_id] = []
    user_notes[user_id].append(note)
    await update.message.reply_text(f"📌 Note saved: {note}")

# Main bot
app = ApplicationBuilder().token("8571049598:AAFX88JQJ7DRpOJGZ2ksB6935C4UGOCfJ3A").build()

# Add handlers
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("help", help_command))
app.add_handler(CommandHandler("notes", show_notes))
app.add_handler(CommandHandler("clear", clear_notes))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

print("Bot is running...")
app.run_polling()
