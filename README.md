# 🤖 Alfred AI — Slack Assistant Bot

![Alfred AI](https://img.shields.io/badge/Status-Online-brightgreen)
![Python](https://img.shields.io/badge/Python-3.13-blue)
![Slack](https://img.shields.io/badge/Slack-Bolt-purple)

Alfred AI is a Python-powered Slack assistant designed to bring AI-style interactions, productivity tools, and fun utilities directly into Slack.

Built with **Python**, **Slack Bolt**, and deployed on **Railway**, Alfred runs continuously in the cloud and responds to commands from Slack users.

---

## ✨ Features

### 😂 Joke Generator

Get a random programming joke:

```
/alfred joke
```

Example:

> 😂 Why do programmers hate nature? Too many bugs.

---

### 🧮 Calculator

Perform quick calculations:

```
/alfred calc 5*5
```

Response:

```
🧮 Result: 25
```

---

### 🧠 Random Facts

Generate interesting facts:

```
/alfred fact
```

Example:

> 🌍 A day on Venus is longer than a year on Venus.

---

### 🤖 AI Assistant (Coming Soon)

Future versions will include:

```
/alfred ask <question>
```

Planned capabilities:

- AI conversations
- Knowledge search
- Summaries
- Productivity assistance
- Personal workflows

---

# 🏗️ Architecture

```
Slack Workspace
        |
        |
   Slack Slash Commands
        |
        |
   Slack Bolt Framework
        |
        |
      Python
        |
        |
 Railway Cloud Worker
```

---

# 🛠️ Tech Stack

## Backend
- Python 3.13
- Slack Bolt SDK
- Slack Socket Mode

## Deployment
- Railway

## Development Tools
- Git
- GitHub
- VS Code

---

# 🚀 Running Locally

## Clone repository

```bash
git clone https://github.com/jasonmloza/Alfred-slack-bot.git

cd Alfred-slack-bot
```

---

## Install dependencies

```bash
python -m pip install -r requirements.txt
```

---

## Configure environment variables

Create a `.env` file:

```env
SLACK_BOT_TOKEN=your_slack_bot_token
SLACK_APP_TOKEN=your_slack_app_token
```

---

## Run Alfred

```bash
python app.py
```

You should see:

```
Bolt app is running!
```

---

# 🔐 Security

Secrets are stored using environment variables and are not included in the repository.

Never commit:

```
.env
```

or API keys/tokens.

---

# 🌎 Deployment

Alfred is deployed as a cloud background worker.

Current deployment:

- Automatically starts on deployment
- Runs 24/7
- Connects to Slack through Socket Mode

---

# 📌 Roadmap

## Version 1.1
- [ ] AI model integration
- [ ] Better error handling
- [ ] User preferences

## Version 1.2
- [ ] Memory system
- [ ] Document summarization
- [ ] Web search

## Version 2.0
- [ ] Multi-workspace support
- [ ] Advanced AI agent workflows

---

# 👨‍💻 Author

**Jason Emmanuel Mloza**

AI Developer | Builder | Innovator

GitHub:
https://github.com/jasonmloza

---

⭐ If you like Alfred, consider starring the repository!