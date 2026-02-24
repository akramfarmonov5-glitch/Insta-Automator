import json
import time
import os
import logging
from app.client_factory import get_client
from app.poster import post_image

logger = logging.getLogger(__name__)

QUEUE_FILE = "queue.json"

def init_queue():
    if not os.path.exists(QUEUE_FILE):
        with open(QUEUE_FILE, "w") as f:
            json.dump([], f, indent=4)
        logger.info(f"Bo'sh navbat fayli yaratildi: {QUEUE_FILE}")
    else:
        logger.info(f"Navbat fayli {QUEUE_FILE} allaqachon mavjud.")

def run_queue():
    if not os.path.exists(QUEUE_FILE):
        logger.error(f"Navbat fayli {QUEUE_FILE} topilmadi. Avval 'init-queue' buyrug'ini ishlating.")
        return

    try:
        with open(QUEUE_FILE, "r") as f:
            queue = json.load(f)
    except json.JSONDecodeError:
        logger.error("JSON faylida xatolik bor.")
        return

    if not queue:
        logger.info("Navbat bo'sh.")
        return

    pending_items = [item for item in queue if item.get("status", "pending") == "pending"]
    if not pending_items:
        logger.info("Navbatda kutilayotgan postlar yo'q.")
        return

    cl = get_client()

    for item in queue:
        if item.get("status", "pending") == "pending":
            image_path = item.get("image_path")
            caption = item.get("caption", "")
            first_comment = item.get("first_comment", "")
            delay = item.get("delay", 60) # Postdan keyingi kutish vaqti (sekund)
            
            if not os.path.exists(image_path):
                logger.error(f"Rasm fayli topilmadi: {image_path}. O'tkazib yuborilmoqda.")
                item["status"] = "failed"
                item["error"] = "File not found"
            else:
                try:
                    post_image(cl, image_path, caption, first_comment)
                    item["status"] = "completed"
                    logger.info(f"Keyingi postgacha {delay} sekund kutilmoqda...")
                    time.sleep(delay)
                except Exception as e:
                    item["status"] = "failed"
                    item["error"] = str(e)
                    logger.error(f"Post yuklashda xato: {e}")
            
            # Har qadamda JSON faylni yangilab borish
            with open(QUEUE_FILE, "w") as f:
                json.dump(queue, f, indent=4)
            
    logger.info("Navbatdagi barcha postlar qayta ishlandi.")
