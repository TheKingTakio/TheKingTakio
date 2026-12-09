"""Interfaz web local para clonar tu voz con Qwen3-TTS.

Uso:
    python app.py
Luego abre http://127.0.0.1:7860 en tu navegador.
"""

import gradio as gr

from clonar_voz import IDIOMAS, cargar_modelo, transcribir

_modelos = {}


def obtener_modelo(tamano):
    if tamano not in _modelos:
        _modelos[tamano] = cargar_modelo(tamano)
    return _modelos[tamano]


def generar(audio_ref, transcripcion, texto, idioma, tamano):
    if not audio_ref:
        raise gr.Error("Sube o graba un audio con tu voz.")
    if not texto or not texto.strip():
        raise gr.Error("Escribe el texto que quieres que diga.")
    from pathlib import Path

    ref_texto = transcripcion.strip() if transcripcion else ""
    if not ref_texto:
        ref_texto = transcribir(Path(audio_ref), idioma)

    modelo = obtener_modelo(tamano)
    wavs, sr = modelo.generate_voice_clone(
        text=texto.strip(),
        language=IDIOMAS[idioma],
        ref_audio=audio_ref,
        ref_text=ref_texto,
    )
    return (sr, wavs[0]), ref_texto


with gr.Blocks(title="Clonar mi voz") as demo:
    gr.Markdown("# Clonar mi voz (Qwen3-TTS)\nUsa solo tu voz o la de alguien que te dio permiso.")
    with gr.Row():
        with gr.Column():
            audio_ref = gr.Audio(label="Tu voz (5-15 segundos, sin ruido)", type="filepath",
                                 sources=["upload", "microphone"])
            transcripcion = gr.Textbox(label="Lo que dices en el audio (opcional: si lo dejas vacío, Whisper lo transcribe)")
            texto = gr.Textbox(label="Texto a generar", lines=4,
                               value="Hola, esta es mi voz clonada con Qwen3-TTS.")
            with gr.Row():
                idioma = gr.Dropdown(list(IDIOMAS), value="es", label="Idioma")
                tamano = gr.Radio(["grande", "pequeno"], value="grande", label="Modelo")
            boton = gr.Button("Generar", variant="primary")
        with gr.Column():
            salida = gr.Audio(label="Resultado")
            usada = gr.Textbox(label="Transcripción usada", interactive=False)
    boton.click(generar, [audio_ref, transcripcion, texto, idioma, tamano], [salida, usada])

if __name__ == "__main__":
    demo.launch()
