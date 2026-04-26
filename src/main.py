import sys
import os
import tkinter as tk

if '__file__' in globals():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
else:
    sys.path.insert(0, os.path.dirname(os.path.abspath('src/main.py')))

from gui import ColorQuantizationGUI


def main():
    root = tk.Tk()
    root.geometry("960x640")

    root.update_idletasks()
    x = (root.winfo_screenwidth() // 2) - (960 // 2)
    y = (root.winfo_screenheight() // 2) - (640 // 2)
    root.geometry(f"+{x}+{y}")

    app = ColorQuantizationGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
