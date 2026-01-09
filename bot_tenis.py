


import requests
from bs4 import BeautifulSoup
import time
from telegram import Bot

# -----------------------
# CONFIGURACIÓN
# -----------------------
TOKEN = "PEGA_AQUI_TU_TOKEN"
CHAT_ID = "PEGA_AQUI_TU_CHAT_ID"

bot = Bot(token=TOKEN)

URL = "https://www.flashscore.com/tennis/"

alertas_enviadas = set()

def revisar_medical():
    headers = {"User-Agent": "Mozilla/5.0"}
    r = requests.get(URL, headers=headers)
    soup = BeautifulSoup(r.text, "html.parser")

    textos = soup.get_text().lower()
    if "medical timeout" in textos:
        if "medical timeout" not in alertas_enviadas:
            bot.send_message(
                chat_id=CHAT_ID,
                text="🚨 Posible Medical Timeout detectado en Flashscore"
            )
            alertas_enviadas.add("medical timeout")

while True:
    revisar_medical()
    time.sleep(30)