import io
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from pypdf import PdfReader, PdfWriter


def merge_pdfs(pdf1_path: str, pdf2_path: str, output_path: str) -> None:
    writer = PdfWriter()

    for path in (pdf1_path, pdf2_path):
        reader = PdfReader(path)
        for page in reader.pages:
            writer.add_page(page)

    with open(output_path, "wb") as f:
        writer.write(f)


class PDFCombinatorApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("PDF Combinator")
        self.root.geometry("520x380")
        self.root.resizable(False, False)

        self.pdf1_path = tk.StringVar()
        self.pdf2_path = tk.StringVar()
        self.output_path = tk.StringVar(value="combined.pdf")

        self._build_ui()

    def _build_ui(self):
        padding = {"padx": 24, "pady": 6}

        header = tk.Label(
            self.root,
            text="Combine two PDF files into one",
            font=("", 16, "bold"),
        )
        header.pack(pady=(24, 8))

        subtitle = tk.Label(
            self.root,
            text="Choose your files, then click Combine.",
            fg="#555",
        )
        subtitle.pack(pady=(0, 20))

        self._file_row("First PDF:", self.pdf1_path, self._pick_pdf1)
        self._file_row("Second PDF:", self.pdf2_path, self._pick_pdf2)
        self._file_row("Save as:", self.output_path, self._pick_output, is_save=True)

        self.combine_btn = ttk.Button(
            self.root,
            text="Combine PDFs",
            command=self._combine,
        )
        self.combine_btn.pack(pady=24)

        hint = tk.Label(
            self.root,
            text="Pages from the first PDF come first, then the second.",
            fg="#777",
            font=("", 10),
        )
        hint.pack()

    def _file_row(self, label: str, variable: tk.StringVar, command, is_save: bool = False):
        frame = tk.Frame(self.root)
        frame.pack(fill="x", **{"padx": 24, "pady": 6})

        tk.Label(frame, text=label, width=12, anchor="w").pack(side="left")

        entry = ttk.Entry(frame, textvariable=variable)
        entry.pack(side="left", fill="x", expand=True, padx=(0, 8))

        btn_text = "Save" if is_save else "Browse"
        ttk.Button(frame, text=btn_text, command=command, width=10).pack(side="right")

    def _pick_pdf1(self):
        path = filedialog.askopenfilename(
            title="Choose first PDF",
            filetypes=[("PDF files", "*.pdf")],
        )
        if path:
            self.pdf1_path.set(path)

    def _pick_pdf2(self):
        path = filedialog.askopenfilename(
            title="Choose second PDF",
            filetypes=[("PDF files", "*.pdf")],
        )
        if path:
            self.pdf2_path.set(path)

    def _pick_output(self):
        path = filedialog.asksaveasfilename(
            title="Save combined PDF as",
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf")],
            initialfile="combined.pdf",
        )
        if path:
            if not path.lower().endswith(".pdf"):
                path += ".pdf"
            self.output_path.set(path)

    def _combine(self):
        pdf1 = self.pdf1_path.get().strip()
        pdf2 = self.pdf2_path.get().strip()
        output = self.output_path.get().strip()

        if not pdf1 or not pdf2:
            messagebox.showwarning("Missing files", "Please choose both PDF files.")
            return

        if not output:
            messagebox.showwarning("Missing output", "Please choose where to save the combined PDF.")
            return

        if not output.lower().endswith(".pdf"):
            output += ".pdf"
            self.output_path.set(output)

        try:
            merge_pdfs(pdf1, pdf2, output)
        except Exception:
            messagebox.showerror(
                "Could not combine",
                "Something went wrong. Make sure both files are valid PDFs.",
            )
            return

        messagebox.showinfo("Done", f"Combined PDF saved to:\n{output}")


def main():
    root = tk.Tk()
    PDFCombinatorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
