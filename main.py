import os
from dotenv import load_dotenv
from groq import Groq
from pytubefix import YouTube
import ffmpeg

load_dotenv()

# pytube - download do áudio

yt_video_url = str(input("Insira a URL do vídeo do YouTube: "))
video = YouTube(yt_video_url)
video_title = video.title
filename_title = video_title.replace(" ", "_").replace("/", "_").replace("|", "_")
print(f"Título do vídeo: {video_title}")
audio_stream = video.streams.filter(only_audio=True).first()
audio_stream.download(filename=f"{filename_title}.mp3", output_path="./audios")
print(f"Áudio baixado e salvo como: ./audios/{filename_title}.mp3")

# ffmpeg - conversão de áudio

input_audio = f"./audios/{filename_title}.mp3"
output_audio = f"./audios/{filename_title}_converted.mp3"

(ffmpeg
 .input(input_audio)
 .output(output_audio,
         format='mp3',
         acodec='libmp3lame',
         audio_bitrate='128k'
         )
         .overwrite_output()
         .run()
)

# groq - transcrição

audio_path = output_audio
print(f"Áudio convertido salvo como: {audio_path}")

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

with open(audio_path, "rb") as audio_file:
    transcription = client.audio.transcriptions.create(
        file=audio_file,
        model="whisper-large-v3",
        language="pt"
    )

os.system('cls' if os.name == 'nt' else 'clear')

transcription_text = transcription.text

# groq - resumo

prompt_resumo = f"""
Você é um assistente especializado em criar resumos objetivos de vídeos.

Tarefa:
Resuma o conteúdo do texto abaixo.

Regras:
- Use no máximo 6 tópicos (se necessário, aumente o número de tópicos para vídeos educativos ou explicativos)
- Cada tópico deve ter no máximo 2 frases curtas
- Seja direto e técnico
- Não repita informações
- Inclua introdução e conclusão, mas não de opiniões
- Mencione sempre no início "Resumindo o vídeo: {video_title}"
- Pule uma linha antes do primeiro tópico e pule uma linha após o último tópico
- Na última linha, adicione o número de tokens usados no resumo, no formato "Número de tokens usados: X"
- Se o vídeo for educativo ou explicativo sobre um tema específico (como Matemática, História, Ciências, etc.), explique o conceito principal de forma clara, incluindo definições, fórmulas (se houver) e para que é utilizado, além de dar um exemplo simples.
- Não repita a explicação de cada conceito ao longo dos tópicos, mas adicione uma breve definição ou explicação no primeiro tópico onde o conceito é abordado.

Formato da resposta:
- Lista com marcadores ("-")

Texto:
{transcription_text}
"""


completion = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role": "user",
            "content": prompt_resumo
        }
    ]
)

resumo = completion.choices[0].message.content
print(resumo)