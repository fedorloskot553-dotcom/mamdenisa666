import random
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "8592555029:AAEArFS2BRJidnpnfl2CltsPrCBVWcuZp58"

IMAGES = [
    "https://media.istockphoto.com/id/836139412/ru/%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE/%D0%B1%D0%BE%D0%BB%D1%8C%D1%88%D0%B0%D1%8F-%D0%B6%D0%B8%D1%80%D0%BD%D0%B0%D1%8F-%D1%81%D0%B2%D0%B8%D0%BD%D1%8C%D1%8F-%D1%87%D0%B5%D1%80%D0%BD%D0%BE%D0%B3%D0%BE-%D1%86%D0%B2%D0%B5%D1%82%D0%B0-%D0%BB%D0%B5%D0%B6%D0%B8%D1%82-%D0%BD%D0%B0-%D0%BF%D0%B5%D1%81%D0%BA%D0%B5.jpg?s=256x256&k=20&c=y6yAFu62RwB8uMRu5P4z8aOItet8zo2ITsXPEab42O0=",
    "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQETafGbq7KSB0lGfnF3YPElphoMSprpl1Ktg&s",
    "https://st2.depositphotos.com/1763233/9588/i/450/depositphotos_95885378-stock-photo-woman-with-bunny-ears.jpg"
]

CAPTION = "жир потик"

async def denismompicture(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_photo(
        chat_id=update.effective_chat.id,
        photo=random.choice(IMAGES),
        caption=CAPTION
    )

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("denismompicture", denismompicture))
    app.run_polling()

if __name__ == "__main__":
    main()
