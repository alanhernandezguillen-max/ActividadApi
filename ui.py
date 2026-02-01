import tkinter as tk
from controller import procesarJugadores

class App:
    def __init__(self, root):
        self.root = root
        self.root.title('Steam Players Online')

        self.label = tk.Label(root, text='Estadísticas de Steam:')
        self.label.pack(pady=10)

        self.button = tk.Button(root, text='Actualizar', command=self.actualizar)
        self.button.pack(pady=10)

        self.result_label = tk.Label(root, text='')
        self.result_label.pack(pady=10)

        self.ingame_label = tk.Label(root, text='')
        self.ingame_label.pack(pady=10)

    def actualizar(self):
        jugadores = procesarJugadores()
        if jugadores:
            self.result_label.config(text=f"{jugadores['usuarios_online']} jugadores en línea")
            self.ingame_label.config(text=f"{jugadores['usuarios_ingame']} jugadores jugando")
        else:
            self.result_label.config(text='Error al obtener datos')
            self.ingame_label.config(text='')

    

if __name__ == '__main__':
    root = tk.Tk()
    app = App(root)
    root.mainloop()
