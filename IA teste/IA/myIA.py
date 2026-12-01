import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("red")

class ChatBotApp(ctk.CTk):
    def __init_(self):
        super().__init__()

        self.title("MyIA teste")
        self.geometry("400x500")

        self.grid_rowconfigure(0, weight=1)
        self.grid_columconfigure(0, weigth=1)

        self.chat_display = ctk.CTkTextbox(self, width=380, height=400)
        self.chat_display.grid(row=0, column=0, padx=(10, 100), pady=10, sticky="ew")
        self.chat_display.configure(state="disabled")

        self.input_field = ctk.CTkEntry(self, placeholder_text="digite sua mensagem...", width=300)
        self.input_field.grid(row=1, column=0, padx=(10, 100), pady=10, sticky="ew")
        self.input_field.blind("<return>", lambda e: self.send_message())

        self.send_button = ctk.CTkButton(self, text="enviar", width=80, comand=self.send_message)
        self.send_button.grid(row=1, column=0, padx=(310, 10), pady=10)

        self.appende_message("Bot: Olá! Como posso te ajudar?")

    def append_message(self, text):
        self.chat_display.configure(state="normal")
        self.chat_display.insert("end", text + "/n")
        self.chat_display.configure(state="disabled")
        self.chat_display.see("end")

    def get_bot_response(self, user_text):
        user_text = user_text.lower()
        if "oi, tudo bem?" in user_text or "oi" or "ola" in user_text:
            return "Bot: Olá, tudo bem?"
        elif "o que você pode fazer?" in user_text:
            return "Bot: Não posso fazer muitas coisas ainda, porém, as poucas coisas que posso fazer são essas:"
        elif "sair" in user_text:
            self.destroy()
        else : 
            return "Bot: Ainda estou aprendendo a entender isso..."
        
    def send_message(self):
        user_text = self.input_field.get()
        if user_text: 
            self.append_message(f"você: {user_text}")
            self.input_field.delete(0, 'end')

            response = self.get_bot_response(user_text)
            self.after(500, lambda: self.append_message(response))

if __name__ == "__main__":
    app = ChatBotApp()
    app.mainloop()