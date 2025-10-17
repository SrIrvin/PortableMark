import tkinter as tk
from tkinter import filedialog, messagebox
import os
import re

def run_ui():
    try:
        from core.converter import convert_md_to_pdf
        from core.style_manager import load_style
    except OSError as e:
        tk.Tk().withdraw()
        messagebox.showerror(
            "Dependency Error",
            "WeasyPrint dependencies not found. Please follow installation instructions."
        )
        return

    root = tk.Tk()
    root.title("Markdown → PDF Converter")

    # --- Main Panes ---
    main_pane = tk.PanedWindow(root, orient=tk.VERTICAL)
    main_pane.pack(fill=tk.BOTH, expand=1)

    top_pane = tk.Frame(main_pane)
    main_pane.add(top_pane)

    bottom_pane = tk.Frame(main_pane)
    main_pane.add(bottom_pane)

    # --- Markdown File Selection ---
    tk.Label(top_pane, text="Seleccione archivo .md:").pack(pady=5)
    md_path_var = tk.StringVar()
    tk.Entry(top_pane, textvariable=md_path_var, width=80).pack(pady=5, padx=10)
    tk.Button(top_pane, text="Buscar", command=lambda: md_path_var.set(filedialog.askopenfilename(filetypes=[("Markdown", "*.md")]))).pack()

    # --- XML Style Selection ---
    tk.Label(top_pane, text="Seleccione estilo XML:").pack(pady=5)
    xml_style_path_var = tk.StringVar()
    
    # --- XML Preview ---
    tk.Label(bottom_pane, text="Vista Previa del Estilo XML:").pack(pady=5)
    xml_preview = tk.Text(bottom_pane, height=15, width=80, wrap=tk.WORD)
    xml_preview.pack(pady=5, padx=10, fill=tk.BOTH, expand=1)
    
    xml_preview.tag_config("tag", foreground="#0000FF") # Blue

    def highlight_and_load(content):
        xml_preview.delete("1.0", tk.END)
        xml_preview.insert("1.0", content)
        
        for match in re.finditer(r"<[^>]+>", content):
            start, end = match.span()
            xml_preview.tag_add("tag", f"1.0+{start}c", f"1.0+{end}c")

    def load_style_from_path(path):
        if path and os.path.exists(path):
            xml_style_path_var.set(path)
            with open(path, "r", encoding="utf-8") as f:
                content = f.read()
                highlight_and_load(content)
        else:
            xml_preview.delete("1.0", tk.END)
            xml_style_path_var.set("")

    def select_xml_file():
        path = filedialog.askopenfilename(filetypes=[("XML", "*.xml")])
        if path:
            load_style_from_path(path)

    tk.Entry(top_pane, textvariable=xml_style_path_var, width=80).pack(pady=5, padx=10)
    tk.Button(top_pane, text="Buscar Estilo", command=select_xml_file).pack()

    # --- Default XML Path ---
    try:
        script_dir = os.path.dirname(os.path.abspath(__file__))
        default_xml_path = os.path.normpath(os.path.join(script_dir, '..', 'styles', 'executive.xml'))
        if os.path.exists(default_xml_path):
            load_style_from_path(default_xml_path)
    except Exception as e:
        print(f"Could not load default style: {e}")

    def convert():
        md_path = md_path_var.get()
        xml_path = xml_style_path_var.get()
        if not md_path:
            messagebox.showerror("Error", "Debe seleccionar un archivo Markdown.")
            return
        if not xml_path:
            messagebox.showerror("Error", "Debe seleccionar un archivo de estilo XML.")
            return

        style = load_style(xml_path)
        output_pdf = convert_md_to_pdf(md_path, style)
        messagebox.showinfo("Success", f"PDF Generated:\n{output_pdf}")

    tk.Button(root, text="Convertir a PDF", command=convert, bg="#4CAF50", fg="white").pack(pady=20)
    root.mainloop()
