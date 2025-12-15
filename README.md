# 🎬 YouTube AI Video Summarizer 🤖

Aplicação em **Python** que baixa o áudio de vídeos do YouTube, realiza a **transcrição automática com IA** e gera **resumos curtos, estruturados e objetivos** de forma rápida e eficiente.

---

## ✨ Funcionalidades

* 🎧 Download de **áudio** de vídeos do YouTube
* 🔄 Conversão de áudio para **MP3** com FFmpeg
* 🗣️ **Transcrição automática** (speech-to-text) via Groq
* 🧠 **Resumo inteligente** com prompt otimizado
* 📋 Saída organizada, direta e econômica em tokens

---

## 🛠️ Tecnologias utilizadas

* 🐍 **Python**
* 📥 **pytubefix** – download de áudio do YouTube
* 🎵 **FFmpeg / ffmpeg-python** – conversão de áudio
* ⚡ **Groq API** – transcrição (ASR) e resumo com LLM
* 🔐 **python-dotenv** – gerenciamento de variáveis de ambiente

---

## 📌 Pré-requisitos

* Python **3.10+**
* FFmpeg instalado e disponível no **PATH**
* Conta na **Groq** com **API Key**

---

## 📦 Instalação

```bash
git clone https://github.com/h1toh/youtube-ai-video-summarizer.git
cd youtube-ai-video-summarizer
pip install -r requirements.txt
```

Crie um arquivo `.env` na raiz do projeto:

```env
GROQ_API_KEY=sua_api_key_aqui
```

---

## ▶️ Uso

```bash
python main.py
```

Informe a URL do vídeo do YouTube quando solicitado.
O script irá automaticamente:

1. 🎧 Baixar o áudio
2. 🔄 Converter para MP3
3. 🗣️ Transcrever o conteúdo
4. 🧠 Gerar um resumo estruturado

---

## 📄 Exemplo de saída

```
Resumindo o vídeo: Python in 100 Seconds

- Introduz a linguagem Python e seu objetivo principal.
- Apresenta a sintaxe simples e legível da linguagem.
- Destaca aplicações em ciência de dados, web e automação.
- Explica por que Python é indicado para iniciantes.

Número de tokens usados: 132
```

---

## ⚠️ Observações

* 🧪 O uso da Groq API possui **limite gratuito**
* 💸 Prompts otimizados para reduzir consumo de tokens
* 🎯 Foco total em **Python + IA**, sem frontend complexo

---

## 🚀 Possíveis melhorias

* 🌐 Interface web simples com **Streamlit**
* 📃 Suporte a **playlists**
* 📝 Exportação do resumo para `.txt` ou `.md`
* 🧩 Chunking automático para vídeos longos