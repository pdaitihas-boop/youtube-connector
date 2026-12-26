import os
from fastapi import FastAPI
import requests

app = FastAPI()

API_KEY = os.getenv("YOUTUBE_API_KEY")
CHANNEL_ID = os.getenv("YOUTUBE_CHANNEL_ID")

@app.get("/")
def home():
    return {"status": "YouTube Connector is running"}

@app.get("/channel-stats")
def get_channel_stats():
    url = f"https://www.googleapis.com/youtube/v3/channels?part=statistics,snippet&id={CHANNEL_ID}&key={API_KEY}"
    res = requests.get(url).json()
    if "items" not in res or not res["items"]:
        return {"error": "Channel not found or invalid API key"}
    item = res["items"][0]
    return {
        "channel_name": item["snippet"]["title"],
        "subscribers": item["statistics"]["subscriberCount"],
        "total_views": item["statistics"]["viewCount"],
        "total_videos": item["statistics"]["videoCount"]
    }
