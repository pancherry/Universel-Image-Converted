import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import Image

class ImageConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Universal Image Converter")
        self.root.geometry("500x360")
        self.root.resizable(False, False)
        self.root.configure(bg="#f4f6f9")

        self.selected_files = []

        # UI Elements များ တည်ဆောက်ခြင်း
        self.create_widgets()

    def create_widgets(self):
        # ခေါင်းစဉ် (Header)
        header = tk.Label(
            self.root, 
            text="🖼️ Universal Image Converter", 
            font=("Segoe UI", 16, "bold"), 
            bg="#f4f6f9", 
            fg="#2c3e50"
        )
        header.pack(pady=15)

        # ဖိုင်ရွေးချယ်ရန် Frame
        select_frame = tk.Frame(self.root, bg="#f4f6f9")
        select_frame.pack(pady=5)

        btn_files = tk.Button(
            select_frame, 
            text="📄 ဖိုင်များ ရွေးမည် (Files)", 
            command=self.select_files,
            font=("Segoe UI", 10),
            bg="#3498db", fg="white", 
            width=20, height=2, relief="flat", cursor="hand2"
        )
        btn_files.grid(row=0, column=0, padx=10)

        btn_folder = tk.Button(
            select_frame, 
            text="📁 Folder တစ်ခုလုံး ရွေးမည်", 
            command=self.select_folder,
            font=("Segoe UI", 10),
            bg="#9b59b6", fg="white", 
            width=20, height=2, relief="flat", cursor="hand2"
        )
        btn_folder.grid(row=0, column=1, padx=10)

        # ရွေးချယ်ထားသော ဖိုင်အရေအတွက် ပြသရန် Label
        self.lbl_status = tk.Label(
            self.root, 
            text="ဖိုင် မရွေးချယ်ရသေးပါ", 
            font=("Segoe UI", 10), 
            bg="#f4f6f9", fg="#7f8c8d"
        )
        self.lbl_status.pack(pady=12)

        # Format ရွေးချယ်ရန် Frame
        format_frame = tk.Frame(self.root, bg="#f4f6f9")
        format_frame.pack(pady=5)

        tk.Label(
            format_frame, 
            text="ပြောင်းလိုသော Format:", 
            font=("Segoe UI", 11, "bold"), 
            bg="#f4f6f9", fg="#34495e"
        ).grid(row=0, column=0, padx=10)

        self.format_var = tk.StringVar(value="ICO")
        formats = ["ICO", "PNG", "JPG", "TIF", "WEBP", "BMP"]
        self.combo_format = ttk.Combobox(
            format_frame, 
            textvariable=self.format_var, 
            values=formats, 
            state="readonly", 
            font=("Segoe UI", 11), 
            width=12
        )
        self.combo_format.grid(row=0, column=1, padx=10)

        # Convert ခလုတ်
        btn_convert = tk.Button(
            self.root, 
            text="⚡ စတင်ပြောင်းလဲမည် (Convert Now)", 
            command=self.start_conversion,
            font=("Segoe UI", 12, "bold"), 
            bg="#2ecc71", fg="white", 
            width=28, height=2, relief="flat", cursor="hand2"
        )
        btn_convert.pack(pady=20)

        # Progress Bar
        self.progress = ttk.Progressbar(self.root, orient="horizontal", length=400, mode="determinate")
        self.progress.pack(pady=5)

    def select_files(self):
        filetypes = (
            ("Image files", "*.jpg *.jpeg *.png *.ico *.tif *.tiff *.webp *.bmp"),
            ("All files", "*.*")
        )
        files = filedialog.askopenfilenames(title="ပုံဖိုင်များ ရွေးချယ်ပါ", filetypes=filetypes)
        if files:
            self.selected_files = list(files)
            self.lbl_status.config(
                text=f"✅ စုစုပေါင်း ပုံ {len(self.selected_files)} ပုံ ရွေးချယ်ထားပါသည်", 
                fg="#27ae60"
            )
            self.progress["value"] = 0

    def select_folder(self):
        folder = filedialog.askdirectory(title="ပုံများရှိသော Folder ကို ရွေးချယ်ပါ")
        if folder:
            supported = ('.jpg', '.jpeg', '.png', '.ico', '.tif', '.tiff', '.webp', '.bmp')
            self.selected_files = [
                os.path.join(folder, f) for f in os.listdir(folder) 
                if f.lower().endswith(supported)
            ]
            if self.selected_files:
                self.lbl_status.config(
                    text=f"✅ Folder ထဲမှ ပုံ {len(self.selected_files)} ပုံ တွေ့ရှိပါသည်", 
                    fg="#27ae60"
                )
            else:
                self.lbl_status.config(text="⚠️ ရွေးချယ်ထားသော Folder ထဲတွင် ပုံဖိုင်မရှိပါ", fg="#e67e22")
            self.progress["value"] = 0

    def convert_single_image(self, input_path, output_format):
        output_format = output_format.lower()
        file_dir = os.path.dirname(input_path)
        file_name = os.path.splitext(os.path.basename(input_path))[0]
        output_path = os.path.join(file_dir, f"{file_name}_converted.{output_format}")

        with Image.open(input_path) as img:
            if output_format == 'ico':
                img = img.convert("RGBA")
                icon_sizes = [(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
                img.save(output_path, format='ICO', sizes=icon_sizes)

            elif output_format in ['jpg', 'jpeg']:
                if img.mode in ('RGBA', 'LA') or (img.mode == 'P' and 'transparency' in img.info):
                    background = Image.new("RGB", img.size, (255, 255, 255))
                    background.paste(img, mask=img.split()[-1])
                    img = background
                else:
                    img = img.convert("RGB")
                img.save(output_path, format='JPEG', quality=95)

            elif output_format in ['tif', 'tiff']:
                img.save(output_path, format='TIFF', compression='tiff_lzw')

            else:
                img.save(output_path, format=output_format.upper())

    def start_conversion(self):
        if not self.selected_files:
            messagebox.showwarning("သတိပေးချက်", "ကျေးဇူးပြု၍ ပုံဖိုင် သို့မဟုတ် Folder အရင်ရွေးချယ်ပါ။")
            return

        target_fmt = self.format_var.get()
        total = len(self.selected_files)
        self.progress["maximum"] = total
        success_count = 0
        errors = []

        for index, file_path in enumerate(self.selected_files, start=1):
            try:
                self.convert_single_image(file_path, target_fmt)
                success_count += 1
            except Exception as e:
                errors.append(f"{os.path.basename(file_path)}: {e}")

            # Progress Bar ကို တိုးပေးခြင်း
            self.progress["value"] = index
            self.root.update_idletasks()

        if errors:
            error_msg = "\n".join(errors[:5])
            messagebox.showwarning(
                "ပြီးစီးပါပြီ (အချို့ဖိုင်များ အမှားရှိသည်)", 
                f"အောင်မြင်သည်: {success_count} ပုံ\nမအောင်မြင်ပါ: {len(errors)} ပုံ\n\n{error_msg}"
            )
        else:
            messagebox.showinfo(
                "အောင်မြင်ပါသည်", 
                f"ပုံ {success_count} ပုံလုံးကို {target_fmt} format သို့ အောင်မြင်စွာ ပြောင်းလဲပြီးပါပြီ။\n(မူရင်းဖိုင်ရှိသော Folder ထဲတွင် သိမ်းဆည်းထားပါသည်)"
            )

if __name__ == "__main__":
    root = tk.Tk()
    app = ImageConverterApp(root)
    root.mainloop()