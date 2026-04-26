import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import ImageTk

from image_processor import load_image, image_to_pixels, pixels_to_image, save_image, resize_for_display
from kmeans_clustering import kmeans, quantize_pixels


class ColorQuantizationGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Color Quantization - K-Means Clustering")
        self.root.configure(bg="#2b2b2b")
        self.root.minsize(900, 600)

        self.original_image = None
        self.quantized_image = None
        self.image_path = None

        self._build_ui()

    def _build_ui(self):
        header = tk.Frame(self.root, bg="#1e1e1e", pady=10)
        header.pack(fill=tk.X)

        tk.Label(
            header,
            text="Color Quantization using K-Means",
            font=("Segoe UI", 18, "bold"),
            fg="#ffffff",
            bg="#1e1e1e",
        ).pack()

        controls = tk.Frame(self.root, bg="#2b2b2b", pady=12)
        controls.pack(fill=tk.X, padx=20)

        btn_style = {
            "font": ("Segoe UI", 10),
            "bg": "#3a86ff",
            "fg": "#ffffff",
            "activebackground": "#265ecf",
            "activeforeground": "#ffffff",
            "relief": tk.FLAT,
            "padx": 14,
            "pady": 6,
            "cursor": "hand2",
        }

        self.btn_load = tk.Button(controls, text="Load Image", command=self._load_image, **btn_style)
        self.btn_load.pack(side=tk.LEFT, padx=(0, 10))

        tk.Label(controls, text="Number of Colors (k):", font=("Segoe UI", 10), fg="#cccccc", bg="#2b2b2b").pack(
            side=tk.LEFT, padx=(10, 4)
        )

        self.k_var = tk.IntVar(value=8)
        self.spin_k = tk.Spinbox(
            controls,
            from_=2,
            to=64,
            textvariable=self.k_var,
            width=5,
            font=("Segoe UI", 10),
            bg="#3c3c3c",
            fg="#ffffff",
            buttonbackground="#3c3c3c",
            relief=tk.FLAT,
        )
        self.spin_k.pack(side=tk.LEFT, padx=(0, 10))

        self.btn_quantize = tk.Button(controls, text="▶ Quantize", command=self._quantize, **btn_style)
        self.btn_quantize.pack(side=tk.LEFT, padx=(0, 10))

        save_style = btn_style.copy()
        save_style["bg"] = "#2dc653"
        save_style["activebackground"] = "#1f9e3e"
        self.btn_save = tk.Button(controls, text="💾 Save Result", command=self._save_result, **save_style)
        self.btn_save.pack(side=tk.LEFT)

        self.status_var = tk.StringVar(value="Ready — load an image to begin.")
        status_bar = tk.Label(
            self.root,
            textvariable=self.status_var,
            font=("Segoe UI", 9),
            fg="#999999",
            bg="#1e1e1e",
            anchor=tk.W,
            padx=10,
            pady=4,
        )
        status_bar.pack(fill=tk.X, side=tk.BOTTOM)

        display_frame = tk.Frame(self.root, bg="#2b2b2b")
        display_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        left_panel = tk.LabelFrame(
            display_frame, text="Original Image", font=("Segoe UI", 10, "bold"), fg="#cccccc", bg="#2b2b2b", bd=1
        )
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))

        self.label_original = tk.Label(left_panel, bg="#1e1e1e", text="No image loaded", fg="#666666")
        self.label_original.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        right_panel = tk.LabelFrame(
            display_frame, text="Quantized Image", font=("Segoe UI", 10, "bold"), fg="#cccccc", bg="#2b2b2b", bd=1
        )
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(5, 0))

        self.label_quantized = tk.Label(right_panel, bg="#1e1e1e", text="Not yet quantized", fg="#666666")
        self.label_quantized.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

    def _load_image(self):
        filetypes = [
            ("Image Files", "*.jpg *.jpeg *.png *.bmp *.tiff"),
            ("All Files", "*.*"),
        ]
        filepath = filedialog.askopenfilename(title="Select an Image", filetypes=filetypes)
        if not filepath:
            return

        try:
            self.original_image = load_image(filepath)
            self.image_path = filepath
            self._display_image(self.original_image, self.label_original)
            self.status_var.set(f"Loaded: {os.path.basename(filepath)}")
            self.quantized_image = None
            self.label_quantized.configure(image="", text="Not yet quantized")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load image:\n{e}")

    def _quantize(self):
        if self.original_image is None:
            messagebox.showwarning("No Image", "Please load an image first.")
            return

        k = self.k_var.get()
        if k < 2:
            messagebox.showwarning("Invalid k", "Number of colors must be at least 2.")
            return

        self.status_var.set(f"Quantizing to {k} colors… please wait.")
        self.root.update_idletasks()

        try:
            pixels, shape = image_to_pixels(self.original_image)
            labels, centroids = kmeans(pixels, k)
            quantized_pixels = quantize_pixels(pixels, labels, centroids)
            self.quantized_image = pixels_to_image(quantized_pixels, shape)
            self._display_image(self.quantized_image, self.label_quantized)
            self.status_var.set(f"Done — quantized to {k} colors.")
        except Exception as e:
            messagebox.showerror("Error", f"Quantization failed:\n{e}")
            self.status_var.set("Quantization failed.")

    def _save_result(self):
        if self.quantized_image is None:
            messagebox.showwarning("No Result", "Please quantize an image first.")
            return

        filetypes = [("PNG", "*.png"), ("JPEG", "*.jpg"), ("BMP", "*.bmp")]
        filepath = filedialog.asksaveasfilename(
            title="Save Quantized Image",
            defaultextension=".png",
            filetypes=filetypes,
            initialfile="quantized_image.png",
        )
        if not filepath:
            return

        try:
            save_image(self.quantized_image, filepath)
            self.status_var.set(f"Saved: {os.path.basename(filepath)}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save image:\n{e}")

    def _display_image(self, pil_image, label_widget):
        display_img = resize_for_display(pil_image, max_size=(450, 450))
        tk_image = ImageTk.PhotoImage(display_img)
        label_widget.configure(image=tk_image, text="")
        label_widget.image = tk_image
