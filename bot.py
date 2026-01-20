# Пример минимальной структуры userbot'а на Telethon
# (устанавливай: pip install telethon)

from telethon import TelegramClient, events
import re

# ────────────────────────────────────────
api_id = 34305494          # свои данные
api_hash = e55601b2916c435dbb174fbf2aee791e
phone = +87712160543    # твой номер

# В какую группу пересылать находки
TARGET_GROUP = -5223453903   # или @username_группы, или int ID

# Слова, которые ищем (базовые формы)
KEYWORDS = {
    'долг': r'\b(долг|долга|долгу|долгом|долги|долгов|должок|должка)\b',
    'секрет': r'\b(секрет|секрета|секрету|секретом|секреты|секретов|секретик)\b'
}

client = TelegramClient('userbot_session', api_id, api_hash)

@client.on(events.NewMessage(chats=None))  # можно указать конкретные чаты
async def monitor(event):
    if event.message.out:  # обычно игнорируем свои же сообщения
        return

    text = event.message.message
    if not text or text.strip().startswith(('http', 't.me/')):
        return

    text_lower = text.lower()

    found_type = None
    for key, pattern in KEYWORDS.items():
        if re.search(pattern, text_lower, re.IGNORECASE):
            found_type = key.upper()
            break

    if found_type:
        sender = await event.get_sender()
        sender_name = (f"@{sender.username}" if sender.username
                       else f"{sender.first_name or ''} {sender.last_name or ''}".strip())
        if not sender_name:
            sender_name = f"ID {sender.id}"

        header = f"🔍 Найдено **{found_type}**\n\nОт: {sender_name}\n\n"
        message_link = f"https://t.me/c/{str(event.chat_id)[4:]}/{event.message.id}" if event.chat_id < 0 else ""

        to_send = header + text
        if message_link:
            to_send += f"\n\nСсылка: {message_link}"

        await client.send_message(TARGET_GROUP, to_send)

async def main():
    await client.start(phone=phone)
    print("Userbot запущен. Мониторим все чаты...")
    await client.run_until_disconnected()

if __name__ == '__main__':
    import asyncio
    asyncio.run(main())