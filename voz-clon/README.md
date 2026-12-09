# Clonar mi voz con Qwen3-TTS

Herramienta gratuita y local para clonar tu voz con [Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS)
(código abierto, del equipo Qwen de Alibaba). Funciona en español y 9 idiomas más.

> Usa solo **tu voz** o la de alguien que te haya dado **permiso**. Suplantar a otra persona es ilegal en muchos países.

## Qué necesitas

- Python 3.10 a 3.12
- Ideal: GPU NVIDIA con 8 GB de VRAM o más (con 4 GB usa `--modelo pequeno`). En Mac con chip M o solo con CPU también funciona, pero más lento.
- Unos 10 GB libres en disco (los modelos se descargan la primera vez).

## Instalación (una sola vez)

```bash
git clone https://github.com/TheKingTakio/TheKingTakio.git
cd TheKingTakio/voz-clon
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Mac / Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

Si tienes GPU NVIDIA y `torch` no la detecta, instala PyTorch con CUDA desde https://pytorch.org (elige tu sistema y copia el comando).

## 1. Graba tu voz

- 5 a 15 segundos, en WAV, en un lugar sin ruido ni música.
- Habla natural, como quieres que suene el resultado.
- Guárdalo en esta carpeta como `mi_voz.wav`. (Los audios no se suben a GitHub: están en `.gitignore`.)

## 2a. Opción fácil: interfaz web

```bash
python app.py
```

Abre http://127.0.0.1:7860, sube o graba tu voz, escribe el texto y pulsa **Generar**.

## 2b. Opción por comandos: muchos audios de una vez

Escribe tus frases en `textos.txt` (una por línea) y ejecuta:

```bash
python clonar_voz.py --voz mi_voz.wav --textos textos.txt
```

Los audios salen en `salida/001.wav`, `salida/002.wav`, ...

Otras opciones:

| Opción | Para qué |
|---|---|
| `--texto "Hola"` | Generar una sola frase |
| `--transcripcion "lo que digo en el audio"` | Saltarte Whisper (da mejor resultado si es exacta) |
| `--modelo pequeno` | Modelo de 0.6B para GPUs con poca memoria |
| `--idioma en` | Otro idioma: es, en, pt, fr, it, de, ru, zh, ja, ko |
| `--salida carpeta` | Cambiar la carpeta de salida |

## Consejos

- Si suena raro, prueba otra grabación más limpia o escribe la transcripción a mano.
- La primera ejecución tarda porque descarga los modelos; luego es mucho más rápida.
- Revisa la licencia del modelo en su repositorio antes de usar los audios con fines comerciales.
