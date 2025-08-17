# Telegram Personal AI Assistant – Ready-to-Run Starter Kit

A fully functional **Personal Assistant AI Agent** for Telegram using **LangChain 0.3.x** and **Google Generative AI (Gemini)**. This project allows conversational AI, agentic workflows, and real-time web search directly inside Telegram.

---

## Features
- **Personal Assistant Role**: Manage tasks, answer questions, and assist users.
- **Conversational AI**: Context-aware responses powered by Gemini.
- **Agentic Workflow**: Uses LangChain to reason and decide actions.
- **Memory**: Stores per-user chat history.
- **Tools**:
  - Web Search via SerpAPI
  - Calculator
  - Extendable custom tools/plugins
- **Admin & Proactive Messaging**:
  - `/send <id> <text>` for admin messages
  - Daily reminders for registered users
- **Commands**: `/start`, `/help`, `/reset`, `/stats`, `/send`

---

## Requirements
- Python 3.10+
- Telegram bot token from `@BotFather`
- Google Gemini API key
- Optional: SerpAPI key for web search

---

## Setup Environment (.env)
```env
TELEGRAM_BOT_TOKEN=123456:your-bot-token
GEMINI_API_KEY=your-gemini-api-key
ADMIN_ID=123456789
SERPAPI_KEY=your-serpapi-key
"# Telegrampersonal_agent" 
