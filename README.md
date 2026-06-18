# Personal AI Bot

A local, privacy-first personal AI assistant built with Python and Streamlit. Run your own conversational AI without cloud dependencies.

## 🚀 Features

- **Local LLM**: Uses Ollama for offline, private AI conversations
- **Web Interface**: Modern Streamlit UI for easy interaction
- **Chat History**: SQLite database stores your conversations
- **Customizable**: Adjust bot personality and settings
- **No Cloud**: Everything runs locally on your machine

## 📋 Prerequisites

- Python 3.9 or higher
- [Ollama](https://ollama.ai) installed and running
- pip (Python package manager)

## 🔧 Setup

Step 1: **Clone or download this project**

Step 2: Create and activate a virtual environment

```bash
python -m venv .venv
```
Step 3: **Install Python dependencies**:
1.
**Windows**
```bash
.venv\Scripts\activate
```
**Linux/Mac**
```bash
source .venv/bin/activate
```

2.
```bash
pip install -r requirements.txt
```

Step 4: **Install and run Ollama**:
   - Download from [ollama.ai](https://ollama.ai)
   - Run the installer
   - Open terminal and pull a model:
     ```bash
     ollama pull qwen2.5:0.5b
     ```
   - Keep Ollama running in the background
   
   -If Ollama is not already running:
    ```bash
    ollama serve
    ```
    Keep this terminal open

Step 5: **Create `.env` file**
  
**Windows**

```bash
copy .env.example .env
```

**Linux/macOS**

```bash
cp .env.example .env
```

   Edit `.env` to customize Ollama API URL and model

## 🎯 Running the Bot

```bash
streamlit run app.py
```
Keep the terminal open in Background 

The bot will open in your browser at `http://localhost:8501`

## 📝 Configuration

Edit `config.json` to customize:
- Bot personality and system prompt
- UI theme and colors
- Chat history limits
- Storage settings

## 📂 Project Structure

```
.
├── app.py                 # Main Streamlit application
├── bot_utils.py          # Ollama client and chat history utilities
├── config.json           # Bot configuration
├── requirements.txt      # Python dependencies
├── .env.example          # Environment variables template
├── .streamlit/
│   └── config.toml       # Streamlit configuration
├── chat_history.db       # SQLite chat database (created on first run)
└── README.md             # This file
```

## 🛠️ Available Models in Ollama

Popular models to try:
- `qwen2.5:0.5b` - Recommended for low-end PCs
- `qwen2.5:1.5b` - Recommended for most users
- `mistral` - Larger model, requires more resources
- `neural-chat` - Conversational assistant
- `llama2` - Legacy model

Pull any model with: `ollama pull <model-name>`

## 🔒 Privacy

- All conversations run locally
- No data sent to cloud services
- Your chat history stays on your machine
- Complete control over your data

## 📚 Troubleshooting

**Ollama connection error?**
- Ensure Ollama is running: `ollama serve`
- Check API URL in `.env` (default: `http://localhost:11434`)

**Slow responses?**
- Check your system resources
- Try a smaller model like `neural-chat`
- Ensure Ollama is your only intensive process

**Out of memory?**
- Reduce context length in config
- Use a smaller model

## 🚀 Future Enhancements

- Multi-turn context management
- Custom knowledge base integration
- Voice input/output
- Web search capabilities
- Model switching UI
- Export conversations

## 📄 License

This project is open source and available for personal use.

## 🤝 Contributing

Feel free to submit issues and enhancement requests!

Made by Iba721 GitHub

## Screenshot

![Personal AI Bot](assets/Screenshot1.png)
![Personal AI Bot](assets/Screenshot2.png)
![Personal AI Bot](assets/Screenshot3.png)