# Matematik 2.6 Telegram Bot

Rasmga o‘xshash inline menyuli boshlang‘ich bot. /start va /menu ishlaydi.
Avto tahlil va skaner hozir faqat BTCUSDT narxini Binance ochiq API orqali ko‘rsatadi. Qolgan bo‘limlar demo; XAUUSD/MT5, AI, signal, copy trade va narx kuzatuvi hali ulanmagan. Real savdo ochilmaydi.

## Ishga tushirish
Python 3.11+ o‘rnating. Terminalda loyiha papkasiga kiring:
```
pip install -r requirements.txt
```
BotFather orqali bot yarating va token oling. Windows PowerShell:
```
$env:TELEGRAM_BOT_TOKEN="TOKENINGIZ"
python bot.py
```
Linux:
```
export TELEGRAM_BOT_TOKEN="TOKENINGIZ"
python bot.py
```
Telegramda botga /start yuboring. Terminal ochiq tursin. Tokenni hech kimga bermang va GitHubga yuklamang.

## GitHub
Yangi repository oching. Add file > Upload files orqali bot.py, requirements.txt, .gitignore va README.md fayllarini yuklang. GitHub kodni saqlaydi, lekin botni doimiy ishga tushirmaydi. 24/7 ishlash uchun alohida VPS yoki hosting kerak.
