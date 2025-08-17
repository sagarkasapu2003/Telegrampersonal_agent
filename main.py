# main.py
import os, asyncio
from dotenv import load_dotenv
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters
from telegram import Update
from agent import agent

load_dotenv()
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID", "0"))
CHAT_IDS = set()

async def cmd_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    CHAT_IDS.add(update.effective_chat.id)
    await update.message.reply_text("👋 Hi! I’m your personal AI assistant. Use /help to see commands.")

async def cmd_help(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Commands: /reset /stats /send <id> <text>")

async def cmd_reset(update: Update, context: ContextTypes.DEFAULT_TYPE):
    agent.memory.clear()
    await update.message.reply_text("🔄 Conversation reset.")

async def cmd_stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"👥 Tracked chats: {len(CHAT_IDS)}")

async def cmd_send(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        await update.message.reply_text("⛔ Not authorized.")
        return
    try:
        target_id = int(context.args[0])
        text = " ".join(context.args[1:])
    except Exception:
        await update.message.reply_text("Usage: /send <chat_id> <text>")
        return
    await context.bot.send_message(chat_id=target_id, text=f"[Assistant] {text}")
    await update.message.reply_text("✅ Sent.")

async def on_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    try:
        reply = await asyncio.to_thread(agent.run, user_text)
    except Exception as e:
        reply = f"⚠️ Error: {e}"
    await update.message.reply_text(reply)

async def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", cmd_start))
    app.add_handler(CommandHandler("help", cmd_help))
    app.add_handler(CommandHandler("reset", cmd_reset))
    app.add_handler(CommandHandler("stats", cmd_stats))
    app.add_handler(CommandHandler("send", cmd_send))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, on_message))

    async def periodic():
        while True:
            for cid in CHAT_IDS:
                await app.bot.send_message(chat_id=cid, text="⏰ Daily reminder from your assistant!")
            await asyncio.sleep(86400)

    asyncio.create_task(periodic())
    await app.run_polling(close_loop=False)

if __name__ == "__main__":
    asyncio.run(main())