import tkinter as tk
from tkinter import ttk, messagebox
from rdflib import Graph

# Load RDF graph
g = Graph()
g.parse("movies.ttl", format="turtle")

# Extract all unique countries and genres dynamically
countries = sorted(set(str(o) for o in g.objects(None, None) if str(o) in [
    "USA", "India", "Japan", "UK", "France", "Germany", "China", "South Korea", "Australia", "Italy", "Canada"
]))
genres = sorted(set(str(o) for s, p, o in g.triples((None, None, None)) if "genre" in str(p)))

# --- Query Function ---
def query_movies():
    selected_country = country_var.get().strip()
    selected_genre = genre_var.get().strip()

    if not selected_country and not selected_genre:
        messagebox.showwarning("Input Required", "Please select a country, genre, or both.")
        return

    query = """
    PREFIX schema: <http://schema.org/>
    SELECT ?name ?genre ?country ?date
    WHERE {
        ?movie a schema:Movie ;
               schema:name ?name ;
               schema:genre ?genre ;
               schema:countryOfOrigin ?country ;
               schema:datePublished ?date .
    """

    # Dynamically build filters
    if selected_country and selected_genre:
        query += f' FILTER regex(?country, "{selected_country}", "i") . FILTER regex(?genre, "{selected_genre}", "i") '
    elif selected_country:
        query += f' FILTER regex(?country, "{selected_country}", "i") '
    elif selected_genre:
        query += f' FILTER regex(?genre, "{selected_genre}", "i") '

    query += "} ORDER BY ?country ?genre"

    results = g.query(query)
    result_box.config(state='normal')
    result_box.delete(1.0, tk.END)

    count = 0
    for row in results:
        count += 1
        result_box.insert(tk.END, f"{count}. 🎬 {row.name}\n")
        result_box.insert(tk.END, f"   📀 Genre: {row.genre}\n")
        result_box.insert(tk.END, f"   🌍 Country: {row.country}\n")
        result_box.insert(tk.END, f"   📅 Year: {row.date}\n\n")

    if count == 0:
        result_box.insert(tk.END, "⚠️ No matching movies found.\n")

    result_box.config(state='disabled')

# --- Reset Function ---
def reset_fields():
    country_var.set("")
    genre_var.set("")
    result_box.config(state='normal')
    result_box.delete(1.0, tk.END)
    result_box.config(state='disabled')

# --- Main Window ---
root = tk.Tk()
root.title("🎬 Ontology-Based Semantic Integration of Movies and Countries")
root.geometry("880x620")
root.config(bg="#f8f9fa")

# --- Title ---
title_label = tk.Label(root, text="🎥 Semantic Movie Explorer", font=("Segoe UI", 22, "bold"), bg="#f8f9fa", fg="#212529")
title_label.pack(pady=10)
subtitle_label = tk.Label(root, text="Query by Country, Genre, or Both — RDF & SPARQL Integrated", font=("Segoe UI", 11), bg="#f8f9fa", fg="#6c757d")
subtitle_label.pack(pady=2)

# --- Filters Frame ---
frame = tk.Frame(root, bg="#f8f9fa")
frame.pack(pady=20)

# Country Dropdown
tk.Label(frame, text="🌍 Country:", font=("Segoe UI", 12, "bold"), bg="#f8f9fa", fg="#343a40").grid(row=0, column=0, padx=10, pady=10, sticky='e')
country_var = tk.StringVar()
country_dropdown = ttk.Combobox(frame, textvariable=country_var, values=countries, width=25, state="readonly")
country_dropdown.grid(row=0, column=1, padx=10, pady=10)

# Genre Dropdown
tk.Label(frame, text="📀 Genre:", font=("Segoe UI", 12, "bold"), bg="#f8f9fa", fg="#343a40").grid(row=0, column=2, padx=10, pady=10, sticky='e')
genre_var = tk.StringVar()
genre_dropdown = ttk.Combobox(frame, textvariable=genre_var, values=genres, width=25, state="readonly")
genre_dropdown.grid(row=0, column=3, padx=10, pady=10)

# Buttons
button_frame = tk.Frame(root, bg="#f8f9fa")
button_frame.pack(pady=5)
query_btn = tk.Button(button_frame, text="🔍 Search", command=query_movies, font=("Segoe UI", 12, "bold"), bg="#007bff", fg="white", width=14, relief="flat", cursor="hand2")
query_btn.grid(row=0, column=0, padx=10)
reset_btn = tk.Button(button_frame, text="♻️ Reset", command=reset_fields, font=("Segoe UI", 12, "bold"), bg="#6c757d", fg="white", width=14, relief="flat", cursor="hand2")
reset_btn.grid(row=0, column=1, padx=10)

# --- Results Frame ---
result_frame = tk.Frame(root)
result_frame.pack(fill='both', expand=True, padx=20, pady=10)

scrollbar = tk.Scrollbar(result_frame)
scrollbar.pack(side='right', fill='y')

result_box = tk.Text(result_frame, wrap='word', yscrollcommand=scrollbar.set, font=("Consolas", 11), bg="#ffffff", fg="#212529", relief='solid', bd=1)
result_box.pack(fill='both', expand=True)
scrollbar.config(command=result_box.yview)
result_box.config(state='disabled')

# Footer
footer = tk.Label(root, text="Developed by Aryan Kumar | Semantic Web Mini Project", font=("Segoe UI", 9), bg="#f8f9fa", fg="#6c757d")
footer.pack(side="bottom", pady=5)

root.mainloop()
