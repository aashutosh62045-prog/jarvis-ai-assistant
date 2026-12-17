import datetime
import os
import webbrowser

import pyttsx3
import speech_recognition as sr
from openai import OpenAI


class Jarvis:
    def __init__(self) -> None:
        self.wake_word = os.getenv("WAKE_WORD", "jarvis").lower()
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.engine = pyttsx3.init()
        self.engine.setProperty("rate", 175)

        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise RuntimeError("OPENAI_API_KEY is not set")

        self.client = OpenAI(
            api_key=api_key,
            base_url=os.getenv("OPENAI_BASE_URL") or None,
        )
        self.model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        self.messages = [
            {
                "role": "system",
                "content": (
                    "You are JARVIS, a concise and helpful voice assistant. "
                    "Keep spoken answers short and natural."
                ),
            }
        ]

    def listen(self, timeout: int = 5, phrase_limit: int = 12) -> str:
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
            print("Listening...")
            audio = self.recognizer.listen(
                source,
                timeout=timeout,
                phrase_time_limit=phrase_limit,
            )

        try:
            text = self.recognizer.recognize_google(audio)
            print(f"You said: {text}")
            return text.strip()
        except sr.UnknownValueError:
            return ""
        except sr.RequestError as exc:
            print(f"Speech recognition unavailable: {exc}")
            return ""

    def speak(self, text: str) -> None:
        print(f"JARVIS: {text}")
        self.engine.say(text)
        self.engine.runAndWait()

    def handle_command(self, text: str) -> str | None:
        command = text.lower().strip()

        if command in {"exit", "quit", "goodbye", "stop"}:
            return "exit"

        if "time" in command:
            return datetime.datetime.now().strftime("The time is %I:%M %p")

        if "date" in command:
            return datetime.datetime.now().strftime("Today is %A, %B %d, %Y")

        if "open youtube" in command:
            webbrowser.open("https://youtube.com")
            return "Opening YouTube"

        if "open google" in command:
            webbrowser.open("https://google.com")
            return "Opening Google"

        if "open github" in command:
            webbrowser.open("https://github.com")
            return "Opening GitHub"

        if command.startswith("search for "):
            query = command.removeprefix("search for ").strip()
            webbrowser.open(f"https://www.google.com/search?q={query}")
            return f"Searching for {query}"

        return None

    def ask_ai(self, prompt: str) -> str:
        self.messages.append({"role": "user", "content": prompt})
        response = self.client.chat.completions.create(
            model=self.model,
            messages=self.messages,
            max_tokens=200,
        )
        answer = response.choices[0].message.content.strip()
        self.messages.append({"role": "assistant", "content": answer})
        return answer

    def run(self) -> None:
        print(f"JARVIS is ready. Say '{self.wake_word}' to activate.")
        self.speak("JARVIS is ready.")

        while True:
            text = self.listen()
            if not text:
                continue

            if self.wake_word not in text.lower():
                continue

            request = text.lower().replace(self.wake_word, "", 1).strip(" ,")
            if not request:
                self.speak("How can I help?")
                request = self.listen()

            if not request:
                continue

            response = self.handle_command(request)
            if response == "exit":
                self.speak("Goodbye.")
                break
            if response is None:
                response = self.ask_ai(request)

            self.speak(response)
