import argparse
import logging
from app.client_factory import get_client
from app.poster import post_image
from app.queue_runner import init_queue, run_queue

# Logger'ni asosiy faylda sozlash
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[logging.StreamHandler()]
)

logger = logging.getLogger(__name__)

def main():
    parser = argparse.ArgumentParser(description="Instagram Avtomatlashtirish CLI")
    subparsers = parser.add_subparsers(dest="command", help="Mavjud buyruqlar")
    
    # Command: post
    post_parser = subparsers.add_parser("post", help="Bitta rasm va matnni darhol joylash")
    post_parser.add_argument("image", help="Rasm fayliga yo'l")
    post_parser.add_argument("-c", "--caption", default="", help="Post matni (caption)")
    post_parser.add_argument("--comment", default="", help="Birinchi kommentariya")
    
    # Command: init-queue
    subparsers.add_parser("init-queue", help="Navbat uchun bo'sh JSON fayli yaratish")
    
    # Command: run-queue
    subparsers.add_parser("run-queue", help="JSON faylidagi postlarni navbat bilan joylash")
    
    args = parser.parse_args()
    
    if args.command == "post":
        cl = get_client()
        post_image(cl, args.image, args.caption, args.comment)
    elif args.command == "init-queue":
        init_queue()
    elif args.command == "run-queue":
        run_queue()
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
