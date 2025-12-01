# Jarvis AI Assistant

A futuristic, agentic AI assistant capable of system control, vision, and voice interaction. Built with Python (Flask) and a modern HTML/CSS interface.

## 🌟 Features

- **🧠 Advanced Intelligence**: Powered by Google Gemini, Groq, or OpenRouter.
- **💻 System Control**: Can open apps, type text, and control the mouse.
- **👁️ Vision**: Can see your screen and answer questions about it.
- **🗣️ Voice Interaction**: Supports Speech-to-Text and Text-to-Speech.
- **🎨 Futuristic UI**: A premium Neon/Glassmorphism interface.
- **🌐 Web Search**: Can browse the web for real-time information.

## 🚀 Installation

1.  **Clone/Setup**:
    Ensure you are in the project directory.

2.  **Create Virtual Environment**:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## 🔑 Configuration (Important!)

You **MUST** set up your API keys for the AI to work.

1.  Create a file named `.env` in the root directory.
2.  Add your API keys (you only need one of these, but more is better for fallback):

    ```env
    # Google Gemini (Recommended - Free Tier Available)
    GOOGLE_API_KEY=your_gemini_key_here

    # Groq (Fast Inference)
    GROQ_API_KEY=your_groq_key_here

    # OpenRouter (Access to Claude, GPT-4, etc.)
    OPENROUTER_API_KEY=your_openrouter_key_here
    
    # Optional Settings
    VOICE_ENABLED=true
    ```

## 🏃‍♂️ Usage

1.  **Start the Server**:
    ```bash
    ./venv/bin/python main.py
    ```

2.  **Open the Interface**:
    Go to [http://localhost:8000](http://localhost:8000) in your browser.

3.  **Interact**:
    - **Type**: "Open Calculator", "Search for AI news", "What is on my screen?"
    - **Voice**: Click the microphone icon to speak.

## 🛠️ Troubleshooting

- **"Language centers offline"**: This means you haven't set up your `.env` file with valid API keys.
- **"Address already in use"**: Another instance is running. Run `lsof -i :8000` to find it and `kill <PID>` to stop it.