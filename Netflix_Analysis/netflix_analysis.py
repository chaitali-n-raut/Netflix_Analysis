import pandas as pd
import tkinter as tk
from tkinter import ttk, messagebox

# Load dataset
df = pd.read_csv("netflix_titles.csv")
df['listed_in'] = df['listed_in'].fillna('')
df['description'] = df['description'].fillna('')

# Function to recommend shows
def recommend(choice, top_n=5):
    choice = choice.lower()
    filtered = df[df['listed_in'].str.lower().str.contains(choice)]
    
    if filtered.empty:
        messagebox.showinfo("No Results", f"No shows found for '{choice}'.")
        return
    
    # Clear previous results
    result_box.delete(1.0, tk.END)
    
    for i, row in filtered.head(top_n).iterrows():
        result_box.insert(tk.END, f"🎬 {row['title']} ({row['type']}) - {row['release_year']}\n")
        result_box.insert(tk.END, f"   📌 {row['description']}\n\n")

# GUI setup
root = tk.Tk()
root.title("Netflix Recommendation System")
root.geometry("700x500")

# Dropdown Label
label = tk.Label(root, text="Choose Category:", font=("Arial", 12))
label.pack(pady=10)

# Dropdown Menu
categories = ["Thriller", "Drama", "Comedy", "Sports", "Romantic", "Series", "Horror", "Documentaries"]
selected_cat = tk.StringVar()
dropdown = ttk.Combobox(root, textvariable=selected_cat, values=categories, state="readonly", width=30)
dropdown.pack(pady=5)

# Button
btn = tk.Button(root, text="Get Recommendations", command=lambda: recommend(selected_cat.get(), top_n=10), bg="red", fg="white", font=("Arial", 12, "bold"))
btn.pack(pady=10)

# Results Box
result_box = tk.Text(root, wrap="word", height=20, width=80, font=("Arial", 10))
result_box.pack(pady=10)

root.mainloop()
