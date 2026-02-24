import os
import logging
from instagrapi import Client
from instagrapi.exceptions import LoginRequired
from app.config import IG_USERNAME, IG_PASSWORD, IG_SESSION_FILE, IG_SESSIONID

logger = logging.getLogger(__name__)

def challenge_code_handler(username, choice):
    if choice == 1:
        logger.info("SMS yoki email tasdiqlash talab qilinmoqda.")
        return input("Kodni kiriting: ")
    return False

def change_password_handler(username):
    logger.info("Parolni o'zgartirish talab qilinmoqda.")
    return input("Yangi parolni kiriting: ")

def get_client() -> Client:
    cl = Client()
    
    # Realistik sozlamalar (BadPassword / lock oldini olish uchun)
    cl.delay_range = [1, 3]
    
    cl.challenge_code_handler = challenge_code_handler
    cl.change_password_handler = change_password_handler
    
    session_file = IG_SESSION_FILE
    
    # Sessiyani yuklashga urinish
    if os.path.exists(session_file):
        logger.info(f"Sessiya yuklanmoqda: {session_file}")
        try:
            cl.load_settings(session_file)
            cl.login(IG_USERNAME, IG_PASSWORD)
            
            # Sessiya yaroqliligini tekshirish
            cl.get_timeline_feed()
            logger.info("Sessiya yaroqli.")
            return cl
        except LoginRequired:
            logger.warning("Sessiya yaroqsiz, qayta login qilinadi.")
        except Exception as e:
            logger.warning(f"Sessiya orqali ulanishda xato: {e}")
            
    # Yangi login
    cl.set_locale('en_US')
    cl.set_country('US')
    
    logger.info("Tizimga kirilmoqda...")
    try:
        if IG_SESSIONID:
            cl.login_by_sessionid(IG_SESSIONID)
        else:
            cl.login(IG_USERNAME, IG_PASSWORD)
        
        cl.dump_settings(session_file)
        logger.info(f"Sessiya saqlandi: {session_file}")
    except Exception as e:
        logger.error(f"Login amalga oshmadi: {e}")
        raise e
        
    return cl
