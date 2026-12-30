import logging
import sys
import time
from pathlib import Path

import nest_asyncio
from dotenv import load_dotenv
from pydantic_ai.exceptions import ModelUnavailableError

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

sys.path.append(str(Path(__file__).resolve().parents[1]))
load_dotenv(Path(__file__).resolve().parents[1] / ".env")

nest_asyncio.apply()
from app.ai.decide import decide

question = "Panel 4 of my HP-S3 is cracked. Order 112-4839201-5528341"

for attempt in range(3):
    try:
        decision = decide(question)
        print(decision.model_dump_json(indent=2))
        break
    except ModelUnavailableError:
        if attempt == 2:
            raise
        print("Server Gemini sibuk (503), mencoba lagi dalam 10 detik...")
        time.sleep(10)
