import streamlit as st
import requests
import base64
import os
import sqlite3
import subprocess
import concurrent.futures
from PIL import Image
from io import BytesIO
from datetime import datetime

# Konfiguration
BASE_PATH = r"C:\Users\Peter\Diffusion"
DB_PATH = os.path.join(BASE_PATH, "experimente.db")
WORKER_URLS = ["http://localhost:8000", "http://localhost:8001", "http://localhost:8002", "http://localhost:8003"]

# --- DATENBANK SETUP (Damit nichts gelöscht wird) ---
def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS images 
                      (id INTEGER PRIMARY KEY, prompt TEXT, gpu_id INTEGER, base64_data TEXT, date TEXT)''')
    conn.commit()
    conn.close()

def save_to_db(prompt, gpu_id, b64_data):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO images (prompt, gpu_id, base64_data, date) VALUES (?, ?, ?, ?)", 
                   (prompt, gpu_id, b64_data, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    conn.commit()
    conn.close()

# --- WORKER LOGIK ---
def call_worker(url, prompt):
    try:
        response = requests.get(f"{url}/generate", params={"prompt": prompt}, timeout=120)
        return response.json()
    except:
        return None

# --- UI ---
st.set_page_config(layout="wide", page_title="AI GPU Manager")
init_db()

st.title("🎨 Multi-GPU Image Lab")

# Sidebar für Hardware
if st.sidebar.button("⚡ GPUs aufwecken"):
    subprocess.Popen([os.path.join(BASE_PATH, "start_all.bat")], shell=True, cwd=BASE_PATH)
    st.sidebar.success("Fenster öffnen sich...")

prompt = st.text_input("Dein Prompt:", "A mystical forest with glowing plants")

if st.button("🚀 Auf allen 4 GPUs generieren"):
    with st.spinner("Alle GPUs arbeiten gleichzeitig..."):
        # PARALLELE AUSFÜHRUNG (ersetzt das Java-Gateway)
        with concurrent.futures.ThreadPoolExecutor() as executor:
            future_to_url = {executor.submit(call_worker, url, prompt): url for url in WORKER_URLS}
            results = [f.result() for f in concurrent.futures.as_completed(future_to_url)]

        # Ergebnisse anzeigen und speichern
        cols = st.columns(4)
        valid_results = [r for r in results if r and "image_base64" in r]
        
        for i, res in enumerate(valid_results):
            gpu = res["gpu"]
            b64 = res["image_base64"]
            save_to_db(prompt, gpu, b64) # Dauerhaft speichern!
            with cols[i]:
                st.image(base64.b64decode(b64), caption=f"GPU {gpu}")

# --- HISTORIE (Damit du deine Experimente siehst) ---
if st.sidebar.checkbox("Bisherige Bilder laden"):
    conn = sqlite3.connect(DB_PATH)
    data = conn.execute("SELECT prompt, base64_data FROM images ORDER BY id DESC LIMIT 8").fetchall()
    for p, b in data:
        st.sidebar.text(p[:20] + "...")
        st.sidebar.image(base64.b64decode(b), width=100)
    conn.close()