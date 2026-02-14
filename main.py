import tkinter as tk
import numpy as np

grid_size = 7
cell_size = 50

class DrawingGrid:
    def __init__(self, root):
        self.root = root
        self.root.title = ('7x7 Drawing Grid')

        self.canvas = tk.Canvas(root, width=grid_size*cell_size, height=grid_size*cell_size, bg='white')
        self.canvas.pack()

        self.grid = [0] * grid_size * grid_size # actually a vector
        self.rectangles = [[None]*grid_size for _ in range(grid_size)]

        self.draw_grid()

        self.canvas.bind('<Button-1>', self.draw_cell)
        self.canvas.bind('<B1-Motion>', self.draw_cell)

        tk.Button(root, text='Clear', command=self.clear_grid).pack(pady=5)
        tk.Button(root, text='Check', command=self.check).pack(pady=5)
    
    def draw_grid(self):
        for r in range(grid_size):
            for c in range(grid_size):
                self.rectangles[r][c] = self.canvas.create_rectangle(c*cell_size, 
                                                                        r*cell_size, 
                                                                        (c+1)*cell_size, 
                                                                        (r+1)*cell_size)
                                                        
    def draw_cell(self, event):
        c, r = event.x // cell_size, event.y // cell_size
        self.grid[r*grid_size + c] = 1
        self.canvas.itemconfig(self.rectangles[r][c], fill='black')

    def clear_grid(self):
        for r in range(grid_size):
            for c in range(grid_size):
                self.grid[r*grid_size + c] = 0
                self.canvas.itemconfig(self.rectangles[r][c], fill="white")

    def check(self):
        print(self.grid)
        
class Network:
    def __init__(self):
        #weights
        self.top_line = [0.2, 0.6, 1.0, 1.0, 1.0, 0.6, 0.2,
                         0.1, 0.8, 0.6, 0.4, 0.6, 0.8, 0.1,
                         0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0,
                         0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0,
                         0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0,
                         0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0,
                         0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
        
        self.top_line = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0,
                         0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0,
                         0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0,
                         0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0,
                         0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0,
                         0.1, 0.8, 0.6, 0.4, 0.6, 0.8, 0.1,
                         0.2, 0.6, 1.0, 1.0, 1.0, 0.6, 0.2,]
        
    def feedforward(self, a):
        a1 = np.maximum(0, )



if __name__ == '__main__':
    root = tk.Tk()
    DrawingGrid(root)
    root.mainloop()