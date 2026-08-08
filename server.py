"""
🎵 Ginko - Servicio de Covers (RVC)

Servidor HTTP que genera covers de canciones con voces de anime.
Despliega este servicio en un GPU gratis (Tencent, ModelScope, Colab, etc.)
y el bot de WhatsApp le hará peticiones.

Uso:
    POST /cover  { "song": "...", "voice": "..." }  -> devuelve audio

Iniciar:
    python server.py  (puerto 8080)
"""

import os
import json
import subprocess
import tempfile
import shutil
import sys
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

# Configuración
PORT = int(os.environ.get("PORT", 8080))
MODELS_DIR = os.path.join(os.path.dirname(__file__), "models")
# Modo: "local" (usa ultimate-rvc/rvc cli en esta máquina) o "replicate" (usa Replicate API)
MODE = os.environ.get("RVC_MODE", "local")
REPLICATE_API_TOKEN = os.environ.get("REPLICATE_API_TOKEN", "")


def generar_cover_local(song, voice_model):
    """Genera un cover usando RVC local (ultimate-rvc o rvc-cli)."""
    # Esta función se implementa según el motor RVC instalado en el GPU.
    # Aquí un ejemplo genérico: separar voces, convertir con RVC, mezclar.
    print(f"[Cover] Generando cover de: {song} con voz {voice_model}")

    # 1. Descargar la canción (yt-dlp)
    audio_path = os.path.join(tempfile.mkdtemp(), "original.mp3")
    if "youtube.com" in song or "youtu.be" in song:
        subprocess.run(["yt-dlp", "-x", "--audio-format", "mp3", "-o", audio_path, song], check=True)
    else:
        # buscar en YouTube por nombre
        subprocess.run(["yt-dlp", "-x", "--audio-format", "mp3",
                        f"ytsearch1:{song}", "-o", audio_path], check=True)

    # 2. Separar voces e instrumental (demucs/audio-separator)
    # subprocess.run(["demucs", "--two-stems", "vocals", audio_path, "-o", sep_dir], check=True)

    # 3. Convertir voces con RVC usando el modelo
    # (aquí se llama a ultimate-rvc o rvc-cli con el modelo .pth)

    # 4. Mezclar voces convertidas + instrumental (ffmpeg)

    # NOTA: La implementación completa depende del motor RVC instalado.
    # Este archivo es el "esqueleto" del servicio; se completa al desplegar.

    output_path = os.path.join(tempfile.mkdtemp(), "cover.mp3")
    # Simular salida (en producción aquí va el cover real)
    with open(output_path, "wb") as f:
        f.write(b"\x00" * 1000)  # placeholder
    return output_path


def generar_cover_replicate(song, voice_model):
    """Genera un cover usando Replicate API (realistic-voice-cloning)."""
    import requests
    if not REPLICATE_API_TOKEN:
        raise Exception("Falta REPLICATE_API_TOKEN")

    url = "https://api.replicate.com/v1/predictions"
    headers = {"Authorization": f"Bearer {REPLICATE_API_TOKEN}"}
    payload = {
        "version": "zsxkib/realistic-voice-cloning:latest",
        "input": {
            "song_input": song,
            "rvc_model": voice_model or "squidward",
            "pitch_change": 0,
        }
    }
    r = requests.post(url, json=payload, headers=headers, timeout=30)
    return r.json()


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps({
            "status": "ok",
            "servicio": "Ginko Cover Service",
            "mode": MODE,
            "endpoint": "POST /cover  {song, voice}"
        }).encode())

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(length)) if length else {}

        song = body.get("song", "")
        voice = body.get("voice", "")

        if not song:
            self.send_response(400)
            self.end_headers()
            self.wfile.write(json.dumps({"error": "Falta 'song'"}).encode())
            return

        try:
            if MODE == "replicate":
                result = generar_cover_replicate(song, voice)
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(json.dumps(result).encode())
            else:
                output = generar_cover_local(song, voice)
                # Enviar el archivo de audio
                with open(output, "rb") as f:
                    audio = f.read()
                self.send_response(200)
                self.send_header("Content-Type", "audio/mpeg")
                self.send_header("Content-Disposition", "attachment; filename=cover.mp3")
                self.end_headers()
                self.wfile.write(audio)
        except Exception as e:
            print(f"[Cover] Error: {e}")
            self.send_response(500)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"error": str(e)}).encode())

    def log_message(self, format, *args):
        print(f"[Server] {format % args}")


if __name__ == "__main__":
    os.makedirs(MODELS_DIR, exist_ok=True)
    print(f"🎵 Ginko Cover Service iniciando en puerto {PORT} (modo: {MODE})")
    print(f"   Coloca tus modelos RVC (.pth) en: {MODELS_DIR}")
    HTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
