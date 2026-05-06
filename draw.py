import tkinter as tk
from tkinter import colorchooser

class DrawingApp:
    def __init__(self, root):  # FIXED
        self.root = root
        self.root.title("Python Rasm Chizish Dasturi")
        self.root.geometry("800x600")

        self.pen_color = "black"
        self.pen_size = 5
        self.old_x = None
        self.old_y = None

        # Top panel
        self.controls_frame = tk.Frame(self.root, bg="lightgray", pady=5)
        self.controls_frame.pack(side=tk.TOP, fill=tk.X)

        tk.Button(self.controls_frame, text="Rang", command=self.choose_color).pack(side=tk.LEFT, padx=10)
        tk.Button(self.controls_frame, text="O'chirgich", command=self.use_eraser).pack(side=tk.LEFT)

        tk.Label(self.controls_frame, text="Hajmi:", bg="lightgray").pack(side=tk.LEFT)
        self.size_slider = tk.Scale(self.controls_frame, from_=1, to=20, orient=tk.HORIZONTAL, command=self.change_size)
        self.size_slider.set(self.pen_size)
        self.size_slider.pack(side=tk.LEFT)

        tk.Button(self.controls_frame, text="Tozalash", command=self.clear_canvas).pack(side=tk.RIGHT, padx=10)

        # Canvas
        self.canvas = tk.Canvas(self.root, bg="white")
        self.canvas.pack(fill=tk.BOTH, expand=True)

        self.canvas.bind('<B1-Motion>', self.paint)
        self.canvas.bind('<ButtonRelease-1>', self.reset_coords)

    def paint(self, event):
        if self.old_x and self.old_y:
            self.canvas.create_line(
                self.old_x, self.old_y, event.x, event.y,
                width=self.pen_size,
                fill=self.pen_color,
                capstyle=tk.ROUND,
                smooth=True
            )
        self.old_x = event.x
        self.old_y = event.y

    def reset_coords(self, event):
        self.old_x = None
        self.old_y = None

    def choose_color(self):
        color = colorchooser.askcolor()[1]
        if color:
            self.pen_color = color

    def use_eraser(self):
        self.pen_color = "white"

    def change_size(self, size):
        self.pen_size = int(size)

    def clear_canvas(self):
        self.canvas.delete("all")


# RUN APP (FIXED)
if __name__ == "__main__":
    root = tk.Tk()
    app = DrawingApp(root)
    root.mainloop()