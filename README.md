# Telegram Bot (图生视频)

这个项目是一个 Telegram 机器人示例：
- 新用户开始对话或进群后会收到欢迎介绍
- 提示可用指令 /img 和 /prompt
- 接收图片与 prompt（目前仅回显，生成逻辑待接入）

## 安装

```bash
pip install -r requirements.txt
```

## 运行

```bash
set TELEGRAM_BOT_TOKEN=你的机器人Token
python bot.py
```

## 用法

- `/start` 或 `/help` 查看说明
- `/img <prompt>` 先发送 prompt，再发送一张图片（或直接发送图片并在说明里写 prompt）
- `/prompt <prompt>` 仅发送 prompt
