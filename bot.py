from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters
import openai

# 🔹 Reemplazá con tu token de Telegram
TOKEN = "8428894399:AAFQaJdaAoMz7htcy8FAAIIWThWOa4sAGB4"

# 🔹 Reemplazá con tu API Key de OpenAI (plan pago)
openai.api_key = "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"

# 🔹 Comando /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "¡Hola! Soy tu bot de recetas y calorías.\n"
        "Escribime un alimento o receta y te digo las calorías."
    )

# 🔹 Función para responder cualquier mensaje usando GPT-3.5-turbo
async def responder(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto_usuario = update.message.text

    try:
        respuesta = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "Eres un asistente experto en nutrición que siempre da recetas y calorías aproximadas."},
                {"role": "user", "content": f"Calcula las calorías y dame una receta saludable para: {texto_usuario}. Responde en español y siempre incluye las calorías."}
            ],
            max_tokens=500
        )
        texto_respuesta = respuesta.choices[0].message.content.strip()
    except Exception as e:
        texto_respuesta = f"Ups, hubo un error: {e}"

    await update.message.reply_text(texto_respuesta)

# 🔹 Crear la aplicación y agregar handlers
app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, responder))

# 🔹 Ejecutar el bot
if __name__ == "__main__":
    app.run_polling()