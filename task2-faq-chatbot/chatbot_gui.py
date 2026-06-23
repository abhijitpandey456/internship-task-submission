"""
FAQ Chatbot — GUI version
----------------------------
A simple chat-style desktop UI (Tkinter, built into Python) on top of
chatbot_engine.FAQChatbot. Satisfies the "Optional: simple chat UI" item
in the task brief.

Run:
    python chatbot_gui.py
"""

import tkinter as tk
from tkinter import scrolledtext

from chatbot_engine import FAQChatbot


class ChatbotGUI:
    def __init__(self, root):
        self.root = root
        self.bot = FAQChatbot(confidence_threshold=0.25)

        root.title("FAQ Chatbot")
        root.geometry("520x600")
        root.configure(bg="#faf8f4")

        self._build_ui()
        self._greet()

    def _build_ui(self):
        header = tk.Label(
            self.root, text="FAQ Support Bot",
            font=("Georgia", 18, "bold"), bg="#1a1d29", fg="white", pady=14
        )
        header.pack(fill="x")

        self.chat_area = scrolledtext.ScrolledText(
            self.root, wrap="word", state="disabled",
            font=("Arial", 11), bg="white", relief="flat", padx=10, pady=10
        )
        self.chat_area.pack(fill="both", expand=True, padx=10, pady=10)
        self.chat_area.tag_config("user", foreground="#1a1d29", justify="right")
        self.chat_area.tag_config("bot", foreground="#2c5f6f", justify="left")
        self.chat_area.tag_config("meta", foreground="#999999", font=("Arial", 8))

        input_frame = tk.Frame(self.root, bg="#faf8f4")
        input_frame.pack(fill="x", padx=10, pady=(0, 10))

        self.entry = tk.Entry(input_frame, font=("Arial", 12))
        self.entry.pack(side="left", fill="x", expand=True, padx=(0, 8))
        self.entry.bind("<Return>", lambda e: self.send_message())
        self.entry.focus()

        send_btn = tk.Button(
            input_frame, text="Send", command=self.send_message,
            bg="#1a1d29", fg="white", relief="flat", padx=16
        )
        send_btn.pack(side="left")

    def _append(self, sender, text, tag, meta=None):
        self.chat_area.configure(state="normal")
        self.chat_area.insert("end", f"{sender}: {text}\n", tag)
        if meta:
            self.chat_area.insert("end", f"   {meta}\n", "meta")
        self.chat_area.insert("end", "\n")
        self.chat_area.configure(state="disabled")
        self.chat_area.see("end")

    def _greet(self):
        self._append(
            "Bot",
            "Hi! Ask me about shipping, returns, payments, or orders. "
            "Type 'list' to see all topics I know about.",
            "bot"
        )

    def send_message(self):
        text = self.entry.get().strip()
        if not text:
            return
        self.entry.delete(0, "end")
        self._append("You", text, "user")

        if text.lower() == "list":
            topics = "\n   - " + "\n   - ".join(self.bot.list_faqs())
            self._append("Bot", "Here are the topics I know about:" + topics, "bot")
            return

        result = self.bot.get_response(text)
        meta = None
        if result["matched_question"]:
            meta = f"(matched: \"{result['matched_question']}\", confidence {result['confidence']})"
        self._append("Bot", result["answer"], "bot", meta=meta)


if __name__ == "__main__":
    root = tk.Tk()
    app = ChatbotGUI(root)
    root.mainloop()
