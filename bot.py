import asyncio
from telethon import TelegramClient, events
from telethon.tl.functions.messages import SendReactionRequest
from telethon.tl.types import ReactionEmoji

# 🔑 Apni details daalo
api_id = 38250564
api_hash = "df9b5ca9aad7789328eb14fa5bf525d1"

client = TelegramClient("userbot", api_id, api_hash)

target_user = None
target_name = None

# 🔹 1. SET TARGET (.id command)
@client.on(events.NewMessage(outgoing=True, pattern=r"\.id(?: |$)(.*)"))
async def set_target(event):
    global target_user, target_name

    try:
        user_input = event.pattern_match.group(1).strip()

        # ✅ Reply method (best)
        if event.is_reply:
            reply = await event.get_reply_message()
            sender = await reply.get_sender()

        # ✅ Username / ID
        elif user_input:
            sender = await client.get_entity(user_input)

        else:
            await event.edit("❌ Reply karo ya username/ID do")
            return

        target_user = sender.id
        target_name = sender.first_name or "User"

        await event.edit(f"✅ Target set: {target_name}")

    except Exception as e:
        print("SET ERROR:", e)
        await event.edit("❌ User nahi mila")

# 🔹 2. AUTO REACTION
@client.on(events.NewMessage(outgoing=True))
async def auto_react(event):
    try:
        await client(SendReactionRequest(
            peer=event.chat_id,
            msg_id=event.id,
            reaction=[ReactionEmoji(emoticon="🤣")]
        ))
    except Exception as e:
        print("REACTION ERROR:", e)

# 🔹 3. EDIT + TAG (1 sec delay)
@client.on(events.NewMessage(outgoing=True))
async def auto_edit_tag(event):
    global target_user, target_name

    text = event.raw_text

    # command skip
    if text.startswith(".id"):
        return

    if not target_user or not text:
        return

    try:
        await asyncio.sleep(1)  # 👈 1 sec delay

        mention = f"[{target_name}](tg://user?id={target_user})"
        new_text = f"{text} {mention}"

        await client.edit_message(event.chat_id, event.id, new_text)

        print("✅ Edited:", new_text)

    except Exception as e:
        print("EDIT ERROR:", e)

# 🚀 Start bot
client.start()
print("✅ UserBot Running...")
client.run_until_disconnected()