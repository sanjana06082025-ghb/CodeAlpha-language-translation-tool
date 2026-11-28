
import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import MyMemoryTranslator

# Language codes
language_codes = {
    "English": "english",
    "Tamil": "tamil india",
    "Hindi": "hindi",
    "Telugu": "telugu",
    "Malayalam": "malayalam",
    "Kannada": "kannada",
    "French": "french",
    "Spanish": "spanish",
    "German": "german",
    "Japanese": "japanese",
    "Korean": "korean"
}

# Translation function
def translate_text():
    text = input_text.get("1.0", tk.END).strip()

    source = source_language.get()
    target = target_language.get()

    if not text:
        messagebox.showwarning("Warning", "Please enter some text!")
        return

    try:
        translator = MyMemoryTranslator(
            source=language_codes[source],
            target=language_codes[target]
        )

        result = translator.translate(text)

        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, result)

    except Exception as e:
        messagebox.showerror("Translation Error", str(e))


# Copy function
def copy_text():
    result = output_text.get("1.0", tk.END).strip()

    if result:
        root.clipboard_clear()
        root.clipboard_append(result)
        messagebox.showinfo("Copied", "Translation copied successfully!")
    else:
        messagebox.showwarning("Warning", "Nothing to copy!")


# Main window
root = tk.Tk()
root.title("Language Translation Tool")
root.geometry("600x600")
root.config(bg="#F2F2F2")

# Heading
heading = tk.Label(
    root,
    text="LANGUAGE TRANSLATOR",
    font=("Arial", 22, "bold"),
    bg="#F2F2F2",
    fg="#333399"
)
heading.pack(pady=20)

# Language selection
language_frame = tk.Frame(root, bg="#F2F2F2")
language_frame.pack(pady=10)

tk.Label(language_frame, text="From:",
         font=("Arial", 12), bg="#F2F2F2").grid(row=0, column=0, padx=10)

source_language = ttk.Combobox(
    language_frame,
    values=list(language_codes.keys()),
    state="readonly",
    width=15
)
source_language.set("English")
source_language.grid(row=0, column=1, padx=10)

tk.Label(language_frame, text="To:",
         font=("Arial", 12), bg="#F2F2F2").grid(row=0, column=2, padx=10)

target_language = ttk.Combobox(
    language_frame,
    values=list(language_codes.keys()),
    state="readonly",
    width=15
)
target_language.set("Tamil")
target_language.grid(row=0, column=3, padx=10)

# Input section
tk.Label(root, text="Enter Text:",
         font=("Arial", 13, "bold"), bg="#F2F2F2").pack(pady=10)

input_text = tk.Text(root, height=6, width=55, font=("Arial", 12))
input_text.pack(pady=5)

# Translate button
translate_button = tk.Button(
    root,
    text="TRANSLATE",
    font=("Arial", 12, "bold"),
    bg="#333399",
    fg="white",
    command=translate_text,
    padx=20,
    pady=8
)
translate_button.pack(pady=15)

# Output section
tk.Label(root, text="Translated Text:",
         font=("Arial", 13, "bold"), bg="#F2F2F2").pack(pady=5)

output_text = tk.Text(root, height=6, width=55, font=("Arial", 12))
output_text.pack(pady=5)

# Copy button
copy_button = tk.Button(
    root,
    text="COPY TRANSLATION",
    font=("Arial", 11, "bold"),
    bg="#228B22",
    fg="white",
    command=copy_text,
    padx=15,
    pady=8
)
copy_button.pack(pady=15)

# Run application
root.mainloop()
