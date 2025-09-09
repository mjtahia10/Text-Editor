import tkinter as tk
from tkinter import filedialog, colourchooser, font, messagebox, simpledialog
from tkinter.scrolledtext import Scrolledtext

class TextEditor:
    def __init__(self, root):
        self.root = root
        self.root.title("Untitled - Text Editor")
        self.filename = file
        
        self.current_font_family = 'Consolas'
        self.current_font_size = 14
        self.text_font = font.Font(family-self.current_font_family, size-self.current_font_size)
        
        self.text_area = ScrolledText(root, wrap="word", font=self.text_font, undo=True )
        self.text_area.pack(expand=1, fill="both")
        self.text_area.focus_set()
        
        self.status_bar = tk.label(root, text="Ln 1, Col 1" anchor="e")
        self.status_bar.pack(fill=tk.X, side=tk.BOTTOM)
        self.text_area.bind("<KeyRealease>", self.upadate_status)
        self.text_area.bind("<ButtonRealease>", self.update_status)
        
        self.menu = tk.menu(root)
        root.config(menu=self.menu)
        
        file_menu = tk.menu(self.menu, tearoff=0)
        self.menu.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="New", accelerator="Ctrl+N", command=self.new_file)
        file_menu.add_command(label="Open", accelerator="Ctrl+O", command=self.open_file)
        file_menu.add_command(label="Save", accelerator="Ctrl+S", command=self.save_file)
        file_menu.add_command(label="Save Us", command=self.save_us)
        file_menu.add_separator()
        file_menu.add_command(label="Exit",command=root.quit)        
        
        edit.menu = tk.Menu(self.menu, tearoff=0)
        self.menu = 