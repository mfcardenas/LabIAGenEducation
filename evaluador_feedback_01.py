
# Evaluador automático con Qwen3 (Ollama)
import os
import re
import time
from pathlib import Path

from openai import OpenAI

# Asegúrate de que este modelo esté disponible en tu instancia de Ollama
#MODEL_NAME = "qwen3.5:4b"
MODEL_NAME = "nemotron-3-nano:4b"
#MODEL_NAME = "lfm2.5-thinking"

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")  # dummy key, no autenticación

# --- Configuración interactiva ---
respuesta = input("¿El modelo utiliza Thinking (etiquetas <think>)? [s/n]: ").strip().lower()
USAR_THINKING = respuesta == "s"

base_dir = "./feedback"
students = sorted([d for d in os.listdir(base_dir) if os.path.isdir(os.path.join(base_dir, d))])

print(f"Estudiantes disponibles: {len(students)}")
limite = input("¿Cuántos estudiantes quieres analizar? (Enter para todos): ").strip()
if limite.isdigit():
    students = students[:int(limite)]

print(f"\nModelo: {MODEL_NAME} | Thinking: {'Sí' if USAR_THINKING else 'No'} | Estudiantes: {len(students)}")

# Prompt base
def build_prompt(essay_text):
    return f'''Eres una profesora universitaria experta en evaluación cualitativa. Evalúa el siguiente ensayo crítico según los criterios establecidos:
    1. Coherencia argumental
    2. Estructura del texto
    3. Uso de fuentes
    4. Redacción y gramática
    5. Originalidad y profundidad

    Para cada criterio, asigna una puntuación entre 0 y 10. Luego, genera una retroalimentación personalizada explicando los puntos fuertes y las áreas a mejorar.

    Ensayo del estudiante:
    """{essay_text}"""
'''

# Llamada con streaming: muestra la respuesta en tiempo real
def evaluate_essay(essay):
    stream = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": "Eres una profesora universitaria experta en evaluación de ensayos."},
            {"role": "user", "content": build_prompt(essay)}
        ],
        temperature=0.3,
        stream=True
    )

    full_content = ""
    think_closed = False
    chunk_count = 0

    for chunk in stream:
        delta = chunk.choices[0].delta.content or ""
        full_content += delta

        if USAR_THINKING and not think_closed:
            # Mientras el modelo razona, mostrar puntos de progreso
            chunk_count += 1
            if chunk_count % 8 == 0:
                print(".", end="", flush=True)
            # Detectar fin del bloque de pensamiento
            if "</think>" in full_content:
                think_closed = True
                after_think = full_content.split("</think>", 1)[1]
                print(f"\n\n{after_think}", end="", flush=True)
        else:
            # Streaming directo al terminal
            print(delta, end="", flush=True)

    print()  # salto de línea al terminar

    if USAR_THINKING:
        full_content = re.sub(r'<think>.*?</think>', '', full_content, flags=re.DOTALL).strip()

    return full_content

# --- Bucle principal ---
total_start = time.time()

for i, student in enumerate(students, 1):
    print(f"\n{'='*55}")
    print(f"  [{i}/{len(students)}] {student}")
    print(f"{'='*55}")

    path = Path(base_dir) / student
    essay_path = path / "ensayo.txt"
    feedback_path = path / "feedback.txt"

    with open(essay_path, "r", encoding="utf-8") as f:
        essay_text = f.read()

    if USAR_THINKING:
        print("Razonando ", end="", flush=True)

    t_start = time.time()
    result = evaluate_essay(essay_text)
    elapsed = time.time() - t_start

    with open(feedback_path, "w", encoding="utf-8") as f:
        f.write(result)

    print(f">> Guardado en {feedback_path} ({elapsed:.1f}s)")

total_elapsed = time.time() - total_start
print(f"\n{'='*55}")
print(f"Evaluación completada: {len(students)} estudiante(s) en {total_elapsed:.1f}s")
print(f"{'='*55}")
