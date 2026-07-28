import os
import random
from dotenv import load_dotenv

from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler


load_dotenv()


app = App(
    token=os.environ["SLACK_BOT_TOKEN"]
)


@app.command("/alfred")
def alfred_command(ack, respond, command):

    ack()

    args = command["text"].lower().strip()


    # AI command placeholder
    if args.startswith("ask "):

        respond(
            "🤖 Alfred AI is currently upgrading. Try /alfred joke, /alfred calc, or /alfred fact!"
        )


    # Calculator
    elif args.startswith("calc "):

        expression = args.replace("calc ", "")

        try:
            result = eval(expression)

            respond(
                f"🧮 Result: {result}"
            )

        except:

            respond(
                "❌ Invalid calculation."
            )


    # Joke generator
    elif args.startswith("joke"):

        jokes = [
            "Why do programmers hate nature? Too many bugs.",
            "Python walked into a bar. No syntax errors.",
            "AI doesn't sleep, it just processes.",
            "Why did the developer go broke? Because they used up all their cache."
        ]

        respond(
            f"😂 {random.choice(jokes)}"
        )


    # Facts
    elif args.startswith("fact"):

        facts = [
            "🌍 A day on Venus is longer than a year on Venus.",
            "🐍 Python was created by Guido van Rossum in 1991.",
            "🧠 The human brain has around 86 billion neurons.",
            "🍯 Honey can last thousands of years without spoiling.",
            "🚀 The first computer bug was an actual moth found in a computer."
        ]

        respond(
            random.choice(facts)
        )


    # Help menu
    else:

        respond(
            """
🤖 Alfred Commands:

/alfred joke - Tell a joke
/alfred calc <math> - Calculate something
/alfred fact - Random fact
/alfred ask <question> - AI mode (coming soon)
"""
        )


if __name__ == "__main__":

    SocketModeHandler(
        app,
        os.environ["SLACK_APP_TOKEN"]
    ).start()