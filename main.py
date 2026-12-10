import tkinter as tk
from tkinter import ttk

SAMPLE = ("Accessible reading layouts can make long passages easier to follow. "
          "Adjust the space between words and the distance between lines to find a comfortable view. "
          "The preview updates as you move each slider.")

class App:
    def __init__(self, root):
        self.root = root
        root.title("Word Gap Reading Preview")
        root.geometry("760x540")
        self.word_gap = tk.IntVar(value=8)
        self.line_gap = tk.IntVar(value=8)
        ttk.Label(root, text="Word Gap Reading Preview", font=("Segoe UI", 19, "bold")).pack(anchor="w", padx=20, pady=(18, 6))
        ttk.Label(root, text="Adjust word and line spacing; the passage preview updates live.").pack(anchor="w", padx=20, pady=(0, 14))
        controls = ttk.LabelFrame(root, text="Spacing controls", padding=14)
        controls.pack(fill="x", padx=20, pady=6)
        self.add_slider(controls, "Word spacing", self.word_gap, 0, 24)
        self.add_slider(controls, "Line spacing", self.line_gap, 0, 24)
        ttk.Button(controls, text="Reset", command=self.reset).pack(anchor="e", pady=(8, 0))
        preview = ttk.LabelFrame(root, text="Text preview", padding=12)
        preview.pack(fill="both", expand=True, padx=20, pady=12)
        self.text = tk.Text(preview, wrap="word", font=("Segoe UI", 15), padx=16, pady=16,
                            bg="white", relief="flat")
        self.text.pack(fill="both", expand=True)
        self.text.insert("1.0", SAMPLE)
        self.text.config(state="disabled")
        self.update_preview()

    def add_slider(self, parent, label, variable, low, high):
        row = ttk.Frame(parent); row.pack(fill="x", pady=5)
        ttk.Label(row, text=label, width=16).pack(side="left")
        ttk.Scale(row, from_=low, to=high, variable=variable,
                  command=lambda value: self.update_preview()).pack(side="left", fill="x", expand=True, padx=10)
        value_label = ttk.Label(row, width=4)
        value_label.pack(side="left")
        variable.trace_add("write", lambda *_: value_label.config(text=str(variable.get())))

    def update_preview(self):
        word = int(self.word_gap.get())
        line = int(self.line_gap.get())
        self.text.config(state="normal")
        self.text.tag_configure("spaced", spacing1=line, spacing3=line)
        # Insert spacing between words while preserving the original sample text.
        self.text.delete("1.0", "end")
        self.text.insert("1.0", SAMPLE.replace(" ", "\u00a0" * 0 + " " * (1 + word // 8)))
        self.text.tag_add("spaced", "1.0", "end")
        self.text.config(state="disabled")

    def reset(self):
        self.word_gap.set(8); self.line_gap.set(8); self.update_preview()

if __name__ == "__main__":
    root = tk.Tk(); App(root); root.mainloop()
