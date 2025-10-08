Nice 👌
Here’s a **professional and clean `README.md`** tailored for your repo:
`git@github.com-ebinesh25:ebinesh25/resume_ai_chatbot.git`
I’ve included project description, setup instructions, Telegram bot config, and contribution guidelines.

---

````markdown
# 🤖 ResumeAI Chatbot

ResumeAI Chatbot is a **Python-based AI assistant** powered by [CrewAI](https://www.crewai.com/) and [Gradio](https://www.gradio.app/).  
It allows users to interactively ask questions about your **skills, experience, and background** by parsing your resume.  
Additionally, it captures user emails for follow-up and sends **real-time Telegram notifications**, making professional networking seamless and automated.

---

## 🚀 Features

- 🧠 **AI Resume Assistant** – Answers user queries using your resume as context.  
- 🌐 **Interactive UI with Gradio** – Clean web interface for users to chat in real time.  
- ✉️ **Lead Capture** – Collects email addresses for follow-ups.  
- 📲 **Telegram Notifications** – Sends instant alerts when someone interacts.  
- 🧩 **Modular Architecture** – Easy to extend with new tools and agents.

---

## 🛠️ Tech Stack

- [Python 3.10+](https://www.python.org/)
- [CrewAI](https://www.crewai.com/)
- [Gradio](https://www.gradio.app/)
- compatible LLM
- [Telegram Bot API](https://core.telegram.org/bots/api)

---

## 📦 Installation

Clone the repository:

```bash
git clone git@github.com:ebinesh25/resume_ai_chatbot.git
cd resume_ai_chatbot
````

Create a virtual environment and install dependencies:

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows use venv\Scripts\activate
pip install -r requirements.txt
```

---

## ⚙️ Configuration

Create a `.env` file in the root of your project:

```bash
cp .env.example .env
```

Then update the values in `.env`:

```env
OPENAI_API_KEY=your_openai_key_here
TELEGRAM_BOT_TOKEN=your_telegram_bot_token
TELEGRAM_CHAT_ID=your_telegram_chat_id
```

---

## 📩 Setting Up Telegram Bot for Notifications

To enable Telegram notifications, follow these steps:

### 1️⃣ Create a New Bot

1. Open Telegram and search for [@BotFather](https://t.me/BotFather).
2. Start a chat and run:

   ```
   /newbot
   ```
3. Follow the prompts and note down the **Bot Token**.

### 2️⃣ Get Your Chat ID

1. Start a chat with your new bot and send any message.

2. Open this URL (replace `<BOT_TOKEN>`):

   ```
   https://api.telegram.org/bot<BOT_TOKEN>/getUpdates
   ```

3. Find `"chat": { "id": ... }` in the JSON response. That’s your **Chat ID**.

### 3️⃣ Test Message with Python

```python
import requests

BOT_TOKEN = "123456789:ABCdefGhIJKlmNoPQRstuVWxyz"
CHAT_ID = "987654321"
MESSAGE = "🚀 New lead captured via ResumeAI Chatbot!"

url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
payload = {"chat_id": CHAT_ID, "text": MESSAGE, "parse_mode": "HTML"}
response = requests.post(url, data=payload)
print(response.json())
```

---

## ▶️ Running the App

Start the Gradio app:

```bash
python main.py
```

The app will be available at:
👉 [http://localhost:7860](http://localhost:7860)

---

## 🧪 Development

To run the app in development mode with auto-reload:

```bash
gradio main.py
```

You can also use tools like [uv](https://docs.astral.sh/uv/) for fast dependency management.

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a new branch: `git checkout -b feature/my-feature`
3. Commit your changes: `git commit -m 'Add my feature'`
4. Push to your fork: `git push origin feature/my-feature`
5. Open a Pull Request 🎉

---

## 📝 License

This project is licensed under the **MIT License**.
See the [LICENSE](./LICENSE) file for details.

---

## 🌟 Acknowledgements

* [CrewAI](https://www.crewai.com/)
* [Gradio](https://www.gradio.app/)
* [Telegram Bot API](https://core.telegram.org/bots/api)

