"""Clona tu voz con Qwen3-TTS y genera un audio por cada línea de un archivo de texto.

Uso básico:
    python clonar_voz.py --voz mi_voz.wav --textos textos.txt

Si no das --transcripcion, Whisper transcribe tu audio de referencia automáticamente.
Los audios salen en la carpeta salida/ (001.wav, 002.wav, ...).
"""

import argparse
import sys
from pathlib import Path

MODELOS = {
    "grande": "Qwen/Qwen3-TTS-12Hz-1.7B-Base",  # mejor calidad, ~8 GB de VRAM
    "pequeno": "Qwen/Qwen3-TTS-12Hz-0.6B-Base",  # más ligero, ~4 GB de VRAM
}

IDIOMAS = {
    "es": "Spanish", "en": "English", "zh": "Chinese", "ja": "Japanese",
    "ko": "Korean", "de": "German", "fr": "French", "ru": "Russian",
    "pt": "Portuguese", "it": "Italian",
}


def elegir_dispositivo():
    import torch

    if torch.cuda.is_available():
        return "cuda:0", torch.bfloat16
    if getattr(torch.backends, "mps", None) and torch.backends.mps.is_available():
        return "mps", torch.float32
    print("Aviso: no encontré GPU. Funcionará en CPU, pero será lento.")
    return "cpu", torch.float32


def transcribir(audio: Path, idioma: str) -> str:
    """Transcribe el audio de referencia con faster-whisper."""
    from faster_whisper import WhisperModel

    print(f"Transcribiendo {audio.name} con Whisper...")
    modelo = WhisperModel("small", device="auto", compute_type="auto")
    segmentos, _ = modelo.transcribe(str(audio), language=idioma)
    texto = " ".join(s.text.strip() for s in segmentos).strip()
    if not texto:
        sys.exit("Whisper no entendió nada en el audio. Revisa que se escuche tu voz.")
    print(f"Transcripción: {texto}")
    return texto


def leer_textos(ruta: Path) -> list[str]:
    """Una frase por línea; ignora líneas vacías y las que empiezan con #."""
    lineas = ruta.read_text(encoding="utf-8").splitlines()
    return [l.strip() for l in lineas if l.strip() and not l.strip().startswith("#")]


def cargar_modelo(tamano: str):
    from qwen_tts import Qwen3TTSModel

    dispositivo, dtype = elegir_dispositivo()
    nombre = MODELOS[tamano]
    print(f"Cargando {nombre} en {dispositivo} (la primera vez se descarga, tarda)...")
    return Qwen3TTSModel.from_pretrained(nombre, device_map=dispositivo, dtype=dtype)


def main():
    p = argparse.ArgumentParser(description="Clona tu voz con Qwen3-TTS.")
    p.add_argument("--voz", required=True, type=Path, help="Audio de referencia con tu voz (WAV, 5-15 s)")
    p.add_argument("--textos", type=Path, help="Archivo .txt con una frase por línea")
    p.add_argument("--texto", help="Una sola frase (en lugar de --textos)")
    p.add_argument("--transcripcion", help="Lo que dices exactamente en --voz (si no, usa Whisper)")
    p.add_argument("--idioma", default="es", choices=IDIOMAS, help="Idioma de salida (por defecto es)")
    p.add_argument("--modelo", default="grande", choices=MODELOS, help="grande (1.7B) o pequeno (0.6B)")
    p.add_argument("--salida", default=Path("salida"), type=Path, help="Carpeta de salida")
    args = p.parse_args()

    if not args.voz.exists():
        sys.exit(f"No encuentro el audio: {args.voz}")
    if args.texto:
        frases = [args.texto]
    elif args.textos:
        frases = leer_textos(args.textos)
    else:
        sys.exit("Indica --texto \"una frase\" o --textos archivo.txt")
    if not frases:
        sys.exit("No hay frases para generar.")

    ref_texto = args.transcripcion or transcribir(args.voz, args.idioma)

    import soundfile as sf

    modelo = cargar_modelo(args.modelo)
    # Se procesa la voz una sola vez y se reutiliza para todas las frases.
    prompt = modelo.create_voice_clone_prompt(ref_audio=str(args.voz), ref_text=ref_texto)

    args.salida.mkdir(parents=True, exist_ok=True)
    idioma = IDIOMAS[args.idioma]
    for i, frase in enumerate(frases, start=1):
        print(f"[{i}/{len(frases)}] {frase}")
        wavs, sr = modelo.generate_voice_clone(text=frase, language=idioma, voice_clone_prompt=prompt)
        destino = args.salida / f"{i:03d}.wav"
        sf.write(destino, wavs[0], sr)
        print(f"   -> {destino}")

    print(f"Listo: {len(frases)} audio(s) en {args.salida}/")


if __name__ == "__main__":
    main()
