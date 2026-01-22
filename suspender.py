import tkinter as tk
from tkinter import ttk
import subprocess
import ctypes
import sys

class SuspenderApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Suspender PC")
        self.root.geometry("300x250")
        self.root.resizable(False, False)

        self.timer_id = None
        self.remaining_seconds = 0

        # Centralizar janela
        self.root.eval('tk::PlaceWindow . center')

        # Frame principal
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Label de status
        self.status_label = ttk.Label(main_frame, text="Suspender em:", font=("Segoe UI", 12))
        self.status_label.pack(pady=(0, 15))

        # Botoes de tempo
        tempos = [
            ("5 minutos", 5),
            ("10 minutos", 10),
            ("30 minutos", 30),
            ("1 hora", 60),
            ("3 horas", 180)
        ]

        self.buttons_frame = ttk.Frame(main_frame)
        self.buttons_frame.pack(fill=tk.X)

        for texto, minutos in tempos:
            btn = ttk.Button(
                self.buttons_frame,
                text=texto,
                command=lambda m=minutos: self.iniciar_timer(m)
            )
            btn.pack(fill=tk.X, pady=2)

        # Label do contador
        self.contador_label = ttk.Label(main_frame, text="", font=("Segoe UI", 14, "bold"))
        self.contador_label.pack(pady=(15, 5))

        # Botao cancelar (inicialmente oculto)
        self.cancelar_btn = ttk.Button(main_frame, text="Cancelar", command=self.cancelar_timer)

        # Ao fechar a janela, cancela o timer
        self.root.protocol("WM_DELETE_WINDOW", self.ao_fechar)

    def iniciar_timer(self, minutos):
        # Cancela timer anterior se existir
        if self.timer_id:
            self.root.after_cancel(self.timer_id)

        self.remaining_seconds = minutos * 60
        self.status_label.config(text="Suspendendo em:")
        self.cancelar_btn.pack(pady=(5, 0))

        # Oculta botoes de tempo
        self.buttons_frame.pack_forget()

        self.atualizar_contador()

    def atualizar_contador(self):
        if self.remaining_seconds <= 0:
            self.suspender_pc()
            return

        mins, secs = divmod(self.remaining_seconds, 60)
        horas, mins = divmod(mins, 60)

        if horas > 0:
            texto = f"{horas:02d}:{mins:02d}:{secs:02d}"
        else:
            texto = f"{mins:02d}:{secs:02d}"

        self.contador_label.config(text=texto)
        self.remaining_seconds -= 1
        self.timer_id = self.root.after(1000, self.atualizar_contador)

    def cancelar_timer(self):
        if self.timer_id:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None

        self.remaining_seconds = 0
        self.status_label.config(text="Suspender em:")
        self.contador_label.config(text="Cancelado!")
        self.cancelar_btn.pack_forget()
        self.buttons_frame.pack(fill=tk.X)

        # Limpa mensagem apos 2 segundos
        self.root.after(2000, lambda: self.contador_label.config(text=""))

    def suspender_pc(self):
        # Suspende o PC usando o comando do Windows
        subprocess.run(["rundll32.exe", "powrprof.dll,SetSuspendState", "0,1,0"], shell=True)
        self.root.quit()

    def ao_fechar(self):
        if self.timer_id:
            self.root.after_cancel(self.timer_id)
        self.root.destroy()

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = SuspenderApp()
    app.run()
