import os
import time
import logging
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

LOG_FILE = os.getenv("FIM_LOG_FILE", "/app/data/fim_events.log")
os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
MONITORED_DIR = os.getenv("FIM_MONITORED_DIR", "/srv/monitored")

# Konfigurasi format log
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

class FIMHandler(FileSystemEventHandler):
    def on_created(self, event):
        if not event.is_directory:
            msg = f"[BERKAS BARU]   : {event.src_path}"
            print(msg)
            logging.info(msg)

    def on_modified(self, event):
        if not event.is_directory:
            msg = f"[DIMODIFIKASI] : {event.src_path}"
            print(msg)
            logging.info(msg)

    def on_deleted(self, event):
        if not event.is_directory:
            msg = f"[TERHAPUS]     : {event.src_path}"
            print(msg)
            logging.info(msg)

if __name__ == "__main__":
    event_handler = FIMHandler()
    observer = Observer()
    observer.schedule(event_handler, MONITORED_DIR, recursive=True)
    observer.start()

    print(f"[*] Real-time Monitoring FIM Aktif pada: {MONITORED_DIR}")
    print("[*] Setiap perubahan akan otomatis tercatat di log.")
    print("[*] Tekan Ctrl + C untuk berhenti.\n")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        print("\n[*] Pemantauan dihentikan.")
    observer.join()
