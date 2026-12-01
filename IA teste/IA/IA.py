
import customtkinter as ctk

# Configurações de aparência
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class ChatBotApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Meu Bot Python")
        self.geometry("400x500")

        # --- Interface ---
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self.chat_display = ctk.CTkTextbox(
            self,
            text_color="#ff3333",
            border_color="#cf2323",
            border_width=1
            
        )

        # Área de chat (texto)
        self.chat_display = ctk.CTkTextbox(self, width=380, height=400)
        self.chat_display.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        self.chat_display.configure(state="disabled") # Bloqueia edição manual

        # Campo de entrada
        self.input_field = ctk.CTkEntry(self, placeholder_text="Digite sua mensagem...", width=300)
        self.input_field.grid(row=1, column=0, padx=(10, 100), pady=10, sticky="ew")
        self.input_field.bind("<Return>", lambda e: self.send_message())

        # Botão enviar
        self.send_button = ctk.CTkButton(self, text="Enviar", width=80, command=self.send_message)
        self.send_button.grid(row=1, column=0, padx=(310, 10), pady=10)

        self.append_message("Bot: Olá! Como posso ajudar você hoje?\n")

    def append_message(self, text):
        self.chat_display.configure(state="normal")
        self.chat_display.insert("end", text + "\n")
        self.chat_display.configure(state="disabled")
        self.chat_display.see("end")

    def get_bot_response(self, user_text):
        # Lógica simples de PLN
        user_text = user_text.lower()
        if "oi" in user_text or "ola" in user_text:
            return "Bot: Olá! Tudo bem?"
        elif "ajuda" in user_text:
            return "Bot: Eu sou um bot feito 100% em Python!"
        elif "sair" in user_text:
            self.destroy()
        else:
            return "Bot: Ainda estou aprendendo a entender isso..."

    def send_message(self):
        user_text = self.input_field.get()
        if user_text:
            self.append_message(f"Você: {user_text}")
            self.input_field.delete(0, 'end')
            
            # Resposta do bot
            response = self.get_bot_response(user_text)
            self.after(500, lambda: self.append_message(response))

if __name__ == "__main__":
    app = ChatBotApp()
    app.mainloop()
