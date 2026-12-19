import tkinter as tk

class DrawingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("рисование!!")
        self.root.geometry("800x600")
        self.points = [] 
    
        self.top_frame = tk.Frame(root)
        self.top_frame.pack(side=tk.TOP, fill=tk.X, pady=5, padx=5)
        self.btn_clear = tk.Button(self.top_frame, text="очистить холст", command=self.clear_canvas)
        self.btn_clear.pack(side=tk.LEFT, padx=5)
        self.btn_save = tk.Button(self.top_frame, text="сохранить линию", command=self.save_points)
        self.btn_save.pack(side=tk.LEFT, padx=5)
        self.label_info = tk.Label(self.top_frame, text="нарисуй линию")
        self.label_info.pack(side=tk.RIGHT, padx=5)
        
        self.canvas = tk.Canvas(root, bg="white", cursor="pencil")
        self.canvas.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        self.canvas.bind("<Button-1>", self.start_draw)  
        self.canvas.bind("<B1-Motion>", self.draw)       
        self.canvas.bind("<ButtonRelease-1>", self.stop_draw) 

    def start_draw(self, event):
        self.points = [] 
        self.points.append((event.x, event.y))
        
    def draw(self, event):
        x, y = event.x, event.y
        self.points.append((x, y))
        if len(self.points) > 1:
            prev_x, prev_y = self.points[-2]
            self.canvas.create_line(prev_x, prev_y, x, y, 
                                    fill="black", width=3, 
                                    smooth=True, capstyle=tk.ROUND)
            
    def stop_draw(self, event):
        print(f"линия закончена! собрано точек: {len(self.points)}")

    def clear_canvas(self):
        self.canvas.delete("all")
        self.points = []
        self.label_info.config(text="нарисуй линию")

    def save_points(self):
        if self.points:
            self.label_info.config(text=f"линия сохранена! точек: {len(self.points)}")
            print("координаты линии:", self.points)
        else:
            self.label_info.config(text="сначала нарисуй что-нибудь")
if __name__ == "__main__":
    root = tk.Tk()
    app = DrawingApp(root)
    root.mainloop()