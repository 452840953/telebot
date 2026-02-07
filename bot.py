import asyncio
import logging
import os
from typing import Final

from telegram import Update
from telegram.constants import ParseMode
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)


WELCOME_TEXT: Final[str] = (
    "你好！我是一个图生视频的机器人。\n"
    "我可以进行 NSFW 生成。\n\n"
    "可用指令：\n"
    "/start - 介绍与帮助\n"
    "/help - 再次显示帮助\n"
    "/img - 提交图片并附带 prompt（用法见下）\n"
    "/prompt - 仅提交 prompt（用法见下）\n\n"
    "使用示例：\n"
    "/img 一个穿着黑色连衣裙的女孩，霓虹灯，赛博朋克风格\n"
    "/prompt 金发，日落海边，胶片质感\n"
)

IMG_USAGE: Final[str] = (
    "请发送一张图片，并在说明里写上 prompt。\n"
    "示例：\n"
    "发送图片并填写说明：一个穿着黑色连衣裙的女孩，霓虹灯，赛博朋克风格"
)

PROMPT_USAGE: Final[str] = "请在 /prompt 后跟上你的 prompt。"


logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(WELCOME_TEXT)


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(WELCOME_TEXT)


async def prompt_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not context.args:
        await update.message.reply_text(PROMPT_USAGE)
        return
    prompt_text = " ".join(context.args)
    await update.message.reply_text(
        f"已收到 prompt：\n{prompt_text}\n\n请等待生成结果。"
    )


async def img_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not context.args:
        await update.message.reply_text(IMG_USAGE)
        return
    prompt_text = " ".join(context.args)
    await update.message.reply_text(
        "请发送一张图片，并在说明里写上你的 prompt。"
    )
    await update.message.reply_text(f"你输入的 prompt：\n{prompt_text}")


async def handle_new_chat_members(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    if update.message is None:
        return
    await update.message.reply_text(WELCOME_TEXT)


async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.message is None or update.message.text is None:
        return
    await update.message.reply_text(
        "收到你的消息。请使用 /img 或 /prompt 提交生成内容。"
    )


async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.message is None:
        return
    caption = update.message.caption or ""
    if not caption:
        await update.message.reply_text(IMG_USAGE)
        return
    await update.message.reply_text(
        f"已收到图片与 prompt：\n{caption}\n\n请等待生成结果。"
    )


async def on_startup(app: Application) -> None:
    logger.info("Bot started.")


def build_application(token: str) -> Application:
    application = Application.builder().token(token).post_init(on_startup).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("img", img_command))
    application.add_handler(CommandHandler("prompt", prompt_command))
    application.add_handler(MessageHandler(filters.StatusUpdate.NEW_CHAT_MEMBERS, handle_new_chat_members))
    application.add_handler(MessageHandler(filters.PHOTO, handle_photo))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))

    return application


def main() -> None:
    token = os.getenv("TELEGRAM_BOT_TOKEN", "8563589565:AAFfmhviY1DZvERlXnk-ZFleWylpb1BGePY").strip()
    if not token:
        raise RuntimeError("Missing TELEGRAM_BOT_TOKEN in environment.")
    application = build_application(token)
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
