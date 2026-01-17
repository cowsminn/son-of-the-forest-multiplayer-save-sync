import time
import os
import requests
import shutil 
import zipfile
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from tkinter import Tk
from tkinter.filedialog import askdirectory  
from dotenv import load_dotenv 

load_dotenv()

Tk().withdraw()
SAVE_FOLDER = askdirectory(title="Selectează folderul de save-uri")
if not SAVE_FOLDER:
    print("Eroare: Nu a fost selectat niciun folder. Ieșire...")
    exit()

WEBHOOK_URL = os.getenv("WEBHOOK_URL")
if not WEBHOOK_URL:
    print("Eroare: Variabila de mediu WEBHOOK_URL nu este setată. Ieșire...")
    exit()

processed_folders = {}
CACHE_TIMEOUT = 5 

class SaveHandler(FileSystemEventHandler):
    def on_created(self, event):
        if os.path.isdir(event.src_path):  
            process_folder(event.src_path)

    def on_modified(self, event):
        if os.path.isdir(event.src_path): 
            process_folder(event.src_path)

def process_folder(folder_path):
    current_time = time.time()
    if folder_path in processed_folders:
        if current_time - processed_folders[folder_path] < CACHE_TIMEOUT:
            print(f"Folderul {folder_path} a fost deja procesat recent. Ignor...")
            return
    processed_folders[folder_path] = current_time

    zip_file_path = create_zip(folder_path)
    send_file(zip_file_path) 
    os.remove(zip_file_path)  

def create_zip(folder_path):

    zip_filename = f"{os.path.basename(folder_path)}.zip"
    zip_path = os.path.join(SAVE_FOLDER, zip_filename)
    print(f"Comprim folderul: {folder_path} -> {zip_path}")
    with zipfile.ZipFile(zip_path, 'w') as zipf:  
        for root, _, files in os.walk(folder_path):
            for file in files:
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, folder_path) 
                zipf.write(file_path, arcname=arcname)
    return zip_path

def wait_for_file(file_path, timeout=10):
    start_time = time.time()
    while time.time() - start_time < timeout:
        try:
            with open(file_path, "rb"):
                return True
        except (PermissionError, FileNotFoundError):
            time.sleep(0.1)
    print(f"Eroare: Fișierul {file_path} nu a devenit accesibil în timp util.")
    return False

def send_file(file_path):
    if wait_for_file(file_path): 
        print(f"Trimit fișierul ZIP: {file_path}")
        with open(file_path, "rb") as f:
            files = {"file": (os.path.basename(file_path), f)}
            payload = {"content": f"Zip sent: **{os.path.basename(file_path)}**"}
            response = requests.post(WEBHOOK_URL, data=payload, files=files)
            if response.status_code == 200:
                print(f"Fișierul ZIP {os.path.basename(file_path)} a fost trimis cu succes.")
            else:
                print(f"Eroare la trimiterea fișierului ZIP: {response.status_code} - {response.text}")

def watch_folder():
    if not os.path.exists(SAVE_FOLDER):
        print(f"Eroare: Folderul de save-uri nu există: {SAVE_FOLDER}")
        return

    print(f"Monitorizez folderul: {SAVE_FOLDER}")
    event_handler = SaveHandler()
    observer = Observer()
    observer.schedule(event_handler, SAVE_FOLDER, recursive=True)
    observer.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()

if __name__ == "__main__":
    watch_folder()
