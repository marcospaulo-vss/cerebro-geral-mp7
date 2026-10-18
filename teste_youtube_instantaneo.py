import sys
from youtube_transcript_api import YouTubeTranscriptApi

sys.stdout.reconfigure(encoding='utf-8')

video_id = '37IWoKFC6t4'
try:
    transcript = YouTubeTranscriptApi().fetch(video_id, languages=['pt', 'pt-BR', 'en'])
    print(f"🔥 SUCESSO TOTAL! Total de falas capturadas: {len(transcript)}")
    for item in list(transcript)[:6]:
        m = int(item.start // 60)
        s = int(item.start % 60)
        print(f"[{m:02d}:{s:02d}] {item.text}")
except Exception as e:
    print("Erro:", e)
