import json 
from dotenv import load_dotenv
import os 
from functions import get_user_lang
from cachetools import TTLCache

lang_cache = TTLCache(maxsize=10000, ttl = 3600)

def get_cached_lang(user_id):
    try:
        return lang_cache[user_id]
    except KeyError:
        lang = get_user_lang(user_id)
        lang_cache[user_id] = lang
        return lang


class Translate:
    def __init__(self, user_id):
        load_dotenv()
        lang = get_cached_lang()
        self.lang = lang
    def get(self,json_to_read):
        with open(f"messages/{self.lang}/welcome.json", "r", encoding="utf-8") as f:
            message = json.load(f)
        return (message[json_to_read])



