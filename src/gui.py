"""gui.py - simple desktop interface for LogLens (Tkinter, built into Python).

Run with: python -m src.gui
"""

import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from tkinter.scrolledtext import ScrolledText

from src.analyzer import build_stats, filter_by_status
from src.cli import load_records
from src.report import format_report


def analyze(path: str, top: int, status=None) -> str:
    """Run the whole pipeline and return the report text (no printing)."""
    records, skipped = load_records(path)
    if status is not None:
        records = filter_by_status(records, status)
    return format_report(build_stats(records, top), skipped)


class LogLensApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("LogLens - Log File Analyzer")
        self.geometry("720x560")
        self.minsize(560, 420)

        self.path_var = tk.StringVar()
        self.top_var = tk.StringVar(value="5")
        self.status_var = tk.StringVar()
        self.message_var = tk.StringVar(value="Choose a log file to begin.")

        self._build_controls()
        self._build_output()

    def _build_controls(self):
        frame = ttk.Frame(self, padding=10)
        frame.pack(fill="x")
        frame.columnconfigure(1, weight=1)

        ttk.Label(frame, text="Log file:").grid(row=0, column=0, sticky="w")
        ttk.Entry(frame, textvariable=self.path_var).grid(row=0, column=1, sticky="ew", padx=6)
        ttk.Button(frame, text="Browse...", command=self.browse).grid(row=0, column=2)

        options = ttk.Frame(frame)
        options.grid(row=1, column=0, columnspan=3, sticky="w", pady=(10, 0))

        ttk.Label(options, text="Top N:").pack(side="left")
        ttk.Spinbox(options, from_=1, to=50, width=5, textvariable=self.top_var).pack(side="left", padx=(4, 16))

        ttk.Label(options, text="Status filter (e.g. 404):").pack(side="left")
        ttk.Entry(options, width=8, textvariable=self.status_var).pack(side="left", padx=(4, 16))

        ttk.Button(options, text="Analyze", command=self.run_analysis).pack(side="left", padx=4)
        ttk.Button(options, text="Save report...", command=self.save_report).pack(side="left", padx=4)

    def _build_output(self):
        self.output = ScrolledText(self, font=("Consolas", 11), wrap="none", state="disabled")
        self.output.pack(fill="both", expand=True, padx=10, pady=(0, 6))
        ttk.Label(self, textvariable=self.message_var, anchor="w").pack(fill="x", padx=10, pady=(0, 8))

    def browse(self):
        path = filedialog.askopenfilename(
            title="Select a log file",
            filetypes=[("Log files", "*.log *.txt"), ("All files", "*.*")],
        )
        if path:
            self.path_var.set(path)
            self.run_analysis()

    def set_output(self, text: str):
        self.output.configure(state="normal")
        self.output.delete("1.0", "end")
        self.output.insert("1.0", text)
        self.output.configure(state="disabled")

    def run_analysis(self):
        path = self.path_var.get().strip()
        if not path:
            messagebox.showwarning("No file", "Please choose a log file first.")
            return

        try:
            top = int(self.top_var.get())
            if top < 1:
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid input", "Top N must be a whole number of 1 or more.")
            return

        status_text = self.status_var.get().strip()
        status = None
        if status_text:
            if not status_text.isdigit():
                messagebox.showerror("Invalid input", "Status filter must be a number like 404.")
                return
            status = int(status_text)

        try:
            report = analyze(path, top, status)
        except FileNotFoundError:
            messagebox.showerror("File not found", f"Could not find:\n{path}")
            return
        except OSError as e:
            messagebox.showerror("Cannot read file", str(e))
            return

        self.set_output(report)
        self.message_var.set(f"Analyzed: {path}")

    def save_report(self):
        text = self.output.get("1.0", "end").strip()
        if not text:
            messagebox.showinfo("Nothing to save", "Run an analysis first.")
            return
        path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text file", "*.txt")])
        if path:
            with open(path, "w", encoding="utf-8") as f:
                f.write(text + "\n")
            self.message_var.set(f"Report saved to {path}")


def main():
    LogLensApp().mainloop()


if __name__ == "__main__":
    main()
