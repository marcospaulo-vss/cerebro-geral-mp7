import time
import os
import sys
from faster_whisper import WhisperModel

sys.stdout.reconfigure(encoding='utf-8')

# Usar o temp_11.mp3 real de 12.8 MB
test_audio = "C:/Users/marco/OneDrive/Desktop/Ia/cerebro-geral-mp7/Maestro/Cursos/Venda_Todo_Santo_Dia_2026/temp/temp_11.mp3"

print("=== BENCHMARK COMPARATIVO REAL: WHISPER BASE vs TINY ===")
print(f"Arquivo de áudio real: temp_11.mp3 ({round(os.path.getsize(test_audio)/(1024*1024), 2)} MB)")

# Teste 1: Modelo TINY
print("\n[1/2] Testando Modelo TINY (int8, 4 threads)...")
t0 = time.time()
model_tiny = WhisperModel("tiny", device="cpu", compute_type="int8", cpu_threads=4)
t_load_tiny = round(time.time() - t0, 2)

t0 = time.time()
segments, info = model_tiny.transcribe(test_audio, language="pt", beam_size=1)
sample_tiny = []
for i, s in enumerate(segments):
    sample_tiny.append(s.text)
    if i >= 10: break # medir primeiros 10 segmentos
t_trans_tiny = round(time.time() - t0, 2)
print(f"Tiny concluido: {t_trans_tiny}s (10 segmentos transcritos)")
print("Trecho Tiny:", "".join(sample_tiny[:3]))

# Teste 2: Modelo BASE
print("\n[2/2] Testando Modelo BASE (int8, 4 threads)...")
t0 = time.time()
model_base = WhisperModel("base", device="cpu", compute_type="int8", cpu_threads=4)
t_load_base = round(time.time() - t0, 2)

t0 = time.time()
segments, info = model_base.transcribe(test_audio, language="pt", beam_size=1)
sample_base = []
for i, s in enumerate(segments):
    sample_base.append(s.text)
    if i >= 10: break # medir primeiros 10 segmentos
t_trans_base = round(time.time() - t0, 2)
print(f"Base concluido: {t_trans_base}s (10 segmentos transcritos)")
print("Trecho Base:", "".join(sample_base[:3]))

ganho = round(t_trans_base / t_trans_tiny, 2) if t_trans_tiny > 0 else 1
print("\n" + "="*55)
print("🏆 RESULTADO COMPARATIVO DE VELOCIDADE:")
print(f"- Modelo Base: {t_trans_base}s")
print(f"- Modelo Tiny: {t_trans_tiny}s")
print(f"- Ganho de Velocidade: Tiny é {ganho}x MAIS RÁPIDO!")
print("="*55)
