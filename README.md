<div align="center">

# 🎵 Ginko-Covers — Covers de Canciones con Voz de Anime

![Python](https://img.shields.io/badge/Python-3.12+-blue?style=flat-square&logo=python)
![RVC](https://img.shields.io/badge/Tech-RVC-brightgreen?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-orange?style=flat-square)
![Status](https://img.shields.io/badge/Status-Proyecto%20Activo-success?style=flat-square)

**Servicio HTTP que genera covers de canciones con voces de anime** usando RVC (Retrieval-based Voice Conversion).

> ### 👑 Creado por [riokuroxi-svg](https://github.com/riokuroxi-svg)

</div>

---

## ✨ ¿Qué es esto?

Es un **servicio de generación de covers de canciones** con inteligencia artificial.
Hace que un personaje de anime (o cualquier voz RVC) **cante cualquier canción**.

El bot de WhatsApp ([Ginko-MD](https://github.com/riokuroxi-svg/Ginko-MD)) le hace peticiones
y este servicio devuelve el cover en audio.

---

## 🧠 ¿Cómo funciona?

El proceso técnico para generar un cover:

```
1. Descargar la canción (YouTube)         →  yt-dlp
2. Separar la voz del instrumental        →  audio-separator (Demucs)
3. Convertir la voz a la del personaje    →  RVC (modelo .pth)
4. Mezclar voz convertida + instrumental  →  ffmpeg
5. Resultado: cover listo
```

Todo esto corre en un **GPU** (la IA de voz necesita GPU para funcionar rápido).

---

## 📦 ¿Qué necesita?

### Hardware / Servicio
- **GPU** (NVIDIA recomendado, 4-8GB VRAM mínimo) para correr RVC.
- Puede ser: un GPU gratis en la nube (Tencent, Colab, Kaggle) o tu propia PC con GPU.

### Software
- Python 3.12+
- RVC (Retrieval-based Voice Conversion) — [ultimate-rvc](https://github.com/JackismyShephard/ultimate-rvc)
- yt-dlp, ffmpeg

### Modelo de voz (opcional)
- Un modelo RVC (`.pth`) del personaje anime que quieras. Se consiguen en:
  - HuggingFace
  - Weights.gg
  - Comunidades de Discord

---

## 🚀 Cómo usar

### 1. Desplegar el servicio
Sube esta carpeta a un entorno con GPU (Tencent Cloud Studio, Colab, Kaggle, tu PC).

### 2. Instalar dependencias
```bash
pip install -r requirements.txt
# + instalar ultimate-rvc / RVC (según la guía del motor que uses)
```

### 3. Colocar el modelo RVC
Pon el modelo (`.pth`) en la carpeta `models/`.

### 4. Iniciar el servicio
```bash
python server.py
```
Anota la URL (ej: `http://tu-servidor:8080`).

### 5. Llamar al servicio
```bash
# POST a /cover con la canción
curl -X POST http://tu-servidor:8080/cover \
  -H "Content-Type: application/json" \
  -d '{"song": "despacito", "voice": "mi_personaje"}'
```
→ Devuelve el audio del cover.

---

## 🔁 Rotación de proveedores (fallback)

Puedes desplegar este mismo servicio en **varios GPU gratis** y el bot de WhatsApp
rotará entre ellos automáticamente. Si uno se apaga, usa el siguiente.

Proveedores posibles:
- 🇨🇳 **Tencent Cloud Studio** — ~166h/mes GPU T4
- 🇨🇳 **Baidu AI Studio** — GPU V100
- 🇫🇷 **HuggingFace ZeroGPU** — H200 (límite diario)
- 🌍 **Google Colab / Kaggle** — T4/P100

---

## 📁 Estructura

```
Ginko-Covers/
  server.py          # El servidor HTTP que genera covers
  requirements.txt   # Dependencias
  models/            # (crear) Modelos RVC (.pth) del personaje
  README.md          # Este archivo
```

---

## ⚠️ Nota importante

- La generación de un cover tarda **1-3 minutos** (no es instantáneo).
- Los GPU gratis pueden **dormirse o desconectarse** (por eso la rotación de proveedores).
- El `server.py` es un **esqueleto funcional**; la parte de RVC real se conecta según el motor que elijas (ultimate-rvc / rvc-cli).

---

## 💜 Créditos

Creado por **[riokuroxi-svg](https://github.com/riokuroxi-svg)** — parte del ecosistema **Ginko**.

- 🐦 GitHub: [riokuroxi-svg](https://github.com/riokuroxi-svg)
- 📸 Instagram: [@__ikg.05](https://www.instagram.com/__ikg.05)
