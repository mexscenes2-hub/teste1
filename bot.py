from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, MessageHandler, ContextTypes, filters

TOKEN = "8756332942:AAHU3l7I5WO1venRv9277AA65x3dQZjtHEo"
ADMIN_ID = 7643560752
PRECO = "R$ 7,00"
CHAVE_PIX = "8a679a37-c963-428d-950e-9a432f7817a8"
LINK_CURSO = "https://t.me/+Ej4NXkhyi_I5YWJh"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📚 O que tem no Vip", callback_data="info")],
        [InlineKeyboardButton("💳 Comprar Vip agora", callback_data="comprar")]
    ]
    await update.message.reply_text(
        "Bem-vindo! 🎬\nAqui você garante acesso completo ao Rmcf Scenes Premium!",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def botoes(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "info":
        await query.message.reply_text(
            "🎯 O VIP inclui:\n\n"
            "• Scenepacks e Clips\n"
            "• Overlays\n"
            "• Projetos\n"
            "• Conteúdos exclusivos\n"
            "• Atualizações frequentes\n\n"
            f"💰 Preço: {PRECO}"
        )
    elif query.data == "comprar":
        await query.message.reply_text(
            f"🛒 Finalizar Compra\n\n"
            "💰 Valor: R$7,00\n\n"
            f"📌 ChavePix: `{CHAVE_PIX}`\n"
            "👤 Nome: Maria Clara Ferreira Marques\n\n"
            "Após realizar o pagamento, envie o comprovante ✅",
            parse_mode="Markdown"
        )

async def receber_comprovante(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user
    await context.bot.forward_message(chat_id=ADMIN_ID, from_chat_id=update.message.chat_id, message_id=update.message.message_id)
    await context.bot.send_message(ADMIN_ID, f"📩 Comprovante de @{user.username} (ID: {user.id}). Use /liberar {user.id} para liberar.")
    await update.message.reply_text("✅ Comprovante recebido! Seu pagamento está aguardando verificação. O acesso será liberado após a confirmação do pagamento. Obrigado! 😘")

async def liberar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.from_user.id != ADMIN_ID:
        return
    try:
        user_id = int(context.args[0])
        await context.bot.send_message(user_id, f"✅ Pagamento confirmado! Aqui está seu link de acesso:\n{LINK_CURSO}")
        await update.message.reply_text("Liberado com sucesso.")
    except:
        await update.message.reply_text("Use: /liberar <ID_DO_USUARIO>")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("liberar", liberar))
app.add_handler(CallbackQueryHandler(botoes))
app.add_handler(MessageHandler(filters.PHOTO | filters.Document.ALL, receber_comprovante))

app.run_polling()