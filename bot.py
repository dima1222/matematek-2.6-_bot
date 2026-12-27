import os
import logging
import asyncio
import json
import urllib.request
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

logging.basicConfig(level=logging.INFO)
log = logging.getLogger(__name__)
# Never put your bot token in source code.
TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "")
MENU = [
    ("📊 Zonalar", "zones"), ("📈 Avto tahlil", "analysis"),
    ("🧭 Multi-taymfreym", "multi"), ("🔎 Skaner", "scan"),
    ("⚡ Avto signal", "signal"), ("📡 Smart Radar", "radar"),
    ("🔔 Narx signali", "alert"), ("💰 Lot kalkulyator", "lot"),
    ("⏱ Sessiyalar", "sessions"), ("🤖 AI yordamchi", "ai"),
    ("🎓 Darslar", "learn"), ("🚀 Copy trade", "copy"),
    ("🏦 Broker", "broker"), ("📞 Aloqa", "contact"),
]
TEXT = {
    "zones": "📊 Zonalar\\nTalab va taklif zonalarini aniqlash uchun grafik ma’lumotlari kerak. Hozircha zona moduli ulanmagan.",
    "multi": "🧭 Multi-taymfreym\\nM1, M5, M15, M30, H1, H4. Bu bo‘lim uchun bozor ma’lumotlari integratsiyasi kerak.",
    "signal": "⚡ Avto signal\\nAvtomatik signal xizmati hozir yoqilmagan. Bot savdo ochmaydi.",
    "radar": "📡 Smart Radar\\nRadar moduli uchun bozor oqimi kerak.",
    "alert": "🔔 Narx signali\\nNarx kuzatuvi hali sozlanmagan.",
    "lot": "💰 Lot kalkulyator\\nHisoblash uchun balans, risk, stop-loss va brokerning kontrakt hajmi kerak. Ushbu demo lotni avtomatik hisoblamaydi.",
    "sessions": "⏱ Sessiyalar\\nLondon, Nyu-York va Osiyo sessiyalari. Vaqtlar yozgi/qishki vaqtga qarab o‘zgaradi.",
    "ai": "🤖 AI yordamchi\\nAI API hali ulanmagan.",
    "learn": "🎓 Darslar\\nBOS — bozor strukturasi buzilishi. FVG — narxdagi nomuvozanat. Bu tushunchalar foydani kafolatlamaydi.",
    "copy": "🚀 Copy trade\\nDemo rejim: nusxalash va real savdo yoqilmagan.",
    "broker": "🏦 Broker\\nBroker API yoki MT5 ulanishi hali sozlanmagan.",
    "contact": "📞 Aloqa\\nAdministrator aloqa ma’lumoti hali kiritilmagan.",
}
def keyboard():
    return InlineKeyboardMarkup([[InlineKeyboardButton(a[0], callback_data=a[1]), InlineKeyboardButton(b[0], callback_data=b[1])]
                                 for a,b in zip(MENU[::2], MENU[1::2])])
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(
        "🤖 Matematik 2.6 | Trading yordamchi\\n\\nOltin, forex va kripto tahlili. Bo‘limni tanlang 👇",
        reply_markup=keyboard())
async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    key = q.data
    if key in ("analysis", "scan"):
        msg = "📈 BTCUSDT — Binance ochiq bozor ma’lumoti\\n"
        try:
            def fetch():
                url = "https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT"
                with urllib.request.urlopen(url, timeout=12) as r:
                    return json.load(r)
            data = await asyncio.to_thread(fetch)
            msg += f"BTC narxi: {float(data['price']):,.2f} USDT\\nFaqat narx, savdo signali emas."
        except Exception:
            log.exception("Market data request failed")
            msg += "Narxni olish imkoni bo‘lmadi. Keyinroq urinib ko‘ring."
    else:
        msg = TEXT.get(key, "Bo‘lim topilmadi.")
    await q.message.reply_text(msg, reply_markup=InlineKeyboardMarkup(
        [[InlineKeyboardButton("🏠 Bosh menyu", callback_data="home")]]))
async def home(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q=update.callback_query
    await q.answer()
    await q.message.reply_text("Bo‘limni tanlang 👇", reply_markup=keyboard())
def main():
    if not TOKEN:
        raise SystemExit("TELEGRAM_BOT_TOKEN environment variable is required")
    app=Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("menu", start))
    app.add_handler(CallbackQueryHandler(home, pattern="^home$"))
    app.add_handler(CallbackQueryHandler(button))
    app.run_polling()
if __name__ == "__main__":
    main()
