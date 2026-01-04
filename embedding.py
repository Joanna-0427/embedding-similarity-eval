import os
import numpy as np
import json
from openai import OpenAI
from utils import make_key


Client = OpenAI()


#“先load全部加载cache
CACHE_FILE = "phase3_rag/cache_day29.json"
if os.path.exists(CACHE_FILE):
    with open(CACHE_FILE,'r',encoding='utf-8') as f:
        cache = json.load(f)
else:
    cache = {}

   
#再改内存dict 新增cache[key]
def get_embeddings(texts):
    key = make_key(texts,model="text-embedding-3-small")
    if key in cache:
        print('embedding cached.')
        return cache[key]
    print(f"call embedding API-batch of {len(texts)}")
    try:
        response = Client.embeddings.create(
            model = "text-embedding-3-small",
            input = texts
        )
        embeddings = [item.embedding for item in response.data]
        cache[key] = embeddings
        save_cache()
        return embeddings
    except Exception as e:
        print(f"Error: {e}")
        return None


# 再全部dump 全 dict”
def save_cache():
    os.makedirs('phase3_rag',exist_ok=True)
    with open(CACHE_FILE,'w',encoding='utf-8') as f:
        json.dump(cache, f, ensure_ascii=False, indent=2)

