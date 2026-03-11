from TikTokLive import TikTokLiveClient
from TikTokLive.events import CommentEvent, ConnectEvent, JoinEvent
from TikTokLive.client.logger import LogLevel
from TikTokLive.client.web.web_settings import WebDefaults
import re
import asyncio
import sys
from dotenv import load_dotenv
import os

load_dotenv()

if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

WebDefaults.tiktok_sign_api_key = os.getenv("TIKTOK_LIVE_API_KEY")


client = TikTokLiveClient(unique_id="@ipidev")


@client.on(ConnectEvent)
async def on_connect(event: ConnectEvent) -> None:
    print(f"Connected to {event.room_id}!")


@client.on(JoinEvent)
async def on_join(event: JoinEvent):
    print(f"@{event.user.unique_id} joined the stream!")


@client.on(CommentEvent)
async def on_comment(event: CommentEvent) -> None:
    comment_text = event.comment
    print(f"@{event.user.unique_id} commented: {event.comment}")

    with open("question.txt", "w") as f:
        f.write(comment_text)


try:
    client.logger.setLevel(LogLevel.INFO.value)
    client.run()
except KeyboardInterrupt:
    print("Stopping...")
    client.stop()
