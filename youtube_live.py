import requests
import time
import dotenv
import os

dotenv.load_dotenv()

VIDEO_ID = os.getenv("YOUTUBE_VIDEO_ID")
API_KEY = os.getenv("YOUTUBE_API_KEY")
processed_ids = set()


def get_live_chat_id(video_id):
    video_url = f"https://www.googleapis.com/youtube/v3/videos?part=liveStreamingDetails&id={video_id}&key={API_KEY}"
    video_data = requests.get(video_url).json()

    live_chat_id = video_data["items"][0]["liveStreamingDetails"]["activeLiveChatId"]

    if not live_chat_id:
        print("Live chat ID not found.")
        return None

    return live_chat_id


def get_live_chat_messages():
    liveChatId = get_live_chat_id(video_id=VIDEO_ID)
    url = f"https://www.googleapis.com/youtube/v3/liveChat/messages?liveChatId={liveChatId}&part=snippet,authorDetails&key={API_KEY}"

    while True:
        response = requests.get(url).json()
        for item in response.get("items", []):

            message_id = item["id"]
            if message_id in processed_ids:
                continue
            processed_ids.add(message_id)
            message = item["snippet"]["displayMessage"]
            with open("question.txt", "w", encoding="utf-8") as f:
                f.write(message)

            print("Message:", message)
        time.sleep(response.get("pollingIntervalMillis", 2000) / 1000)


get_live_chat_messages()
