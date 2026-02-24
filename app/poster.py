import logging
from instagrapi import Client
from typing import Optional

logger = logging.getLogger(__name__)

def post_image(cl: Client, image_path: str, caption: str, first_comment: Optional[str] = None):
    logger.info(f"Rasm yuklanmoqda: {image_path}...")
    try:
        media = cl.photo_upload(image_path, caption)
        logger.info(f"Rasm muvaffaqiyatli yuklandi. Media ID: {media.pk}")
        
        if first_comment:
            logger.info("Birinchi kommentariya yozilmoqda...")
            cl.media_comment(media.pk, first_comment)
            logger.info("Birinchi kommentariya qo'shildi.")
            
        return media
    except Exception as e:
        logger.error(f"Rasmni yuklashda xatolik yuz berdi: {e}")
        raise e
