import tkinter as tk

def analyze_string():
    text = entry.get()

    vowels = "aeiouAEIOU"
    v_count = 0
    c_count = 0
    d_count = 0
    s_count = 0

    for ch in text:
        if ch in vowels:
            v_count += 1
        elif ch.isalpha():
            c_count += 1
        elif ch.isdigit():
            d_count += 1
        elif ch.isspace():
            s_count += 1

    reversed_text = text[::-1]

    clean_text = text.replace(" ", "").lower()
    palindrome_result = "Yes" if clean_text == clean_text[::-1] else "No"

    # Update result labels
    result_values["Vowels"].config(text=v_count)
    result_values["Consonants"].config(text=c_count)
    result_values["Digits"].config(text=d_count)
    result_values["Spaces"].config(text=s_count)
    result_values["Reversed"].config(text=reversed_text)
    result_values["Palindrome"].config(text=palindrome_result)

def clear_all():
    entry.delete(0, tk.END)
    for key in result_values:
        result_values[key].config(text="")

# Main window
root = tk.Tk()
root.title("String Analysis Tool")
root.geometry("450x500")
root.configure(bg="#1e1e2f")

# Title
title = tk.Label(root, text="String Analysis Tool",
                 font=("Helvetica", 18, "bold"),
                 bg="#1e1e2f", fg="#ffffff")
title.pack(pady=15)

# Input Frame
input_frame = tk.Frame(root, bg="#2c2c3e", padx=10, pady=10)
input_frame.pack(pady=10)

entry = tk.Entry(input_frame, width=30, font=("Arial", 12))
entry.pack(pady=5)

# Button Frame
btn_frame = tk.Frame(root, bg="#1e1e2f")
btn_frame.pack(pady=10)

analyze_btn = tk.Button(btn_frame, text="Analyze",
                        bg="#4CAF50", fg="white",
                        width=12, command=analyze_string)
analyze_btn.grid(row=0, column=0, padx=10)

clear_btn = tk.Button(btn_frame, text="Clear",
                      bg="#f44336", fg="white",
                      width=12, command=clear_all)
clear_btn.grid(row=0, column=1, padx=10)

# Result Frame
result_frame = tk.Frame(root, bg="#2c2c3e", padx=15, pady=15)
result_frame.pack(pady=15, fill="both", expand=True)

labels = ["Vowels", "Consonants", "Digits", "Spaces", "Reversed", "Palindrome"]
result_values = {}

for i, label in enumerate(labels):
    tk.Label(result_frame, text=label + ":",
             font=("Arial", 12, "bold"),
             bg="#2c2c3e", fg="#ffffff").grid(row=i, column=0, sticky="w", pady=5)

    val = tk.Label(result_frame, text="",
                   font=("Arial", 12),
                   bg="#2c2c3e", fg="#00ffcc")
    val.grid(row=i, column=1, sticky="w", pady=5)

    result_values[label] = val

root.mainloop()