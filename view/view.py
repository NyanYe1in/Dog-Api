import tkinter as tk

class DogView:
    def __init__(self, root):
        self.root = root
        self.root.title("Dog Explorer")
        self.root.geometry("900x500")
        self.root.configure(bg="#0F172A")

        self.build_ui()

    def build_ui(self):
        main = tk.Frame(self.root, bg="#0F172A")
        main.pack(fill="both", expand=True, padx=20, pady=20)

        # LEFT PANEL
        left = tk.Frame(main, bg="#111827", width=250)
        left.pack(side="left", fill="y")
        left.pack_propagate(False)

        tk.Label(left, text="Search Breed",
                 bg="#111827", fg="white").pack(pady=10)

        self.search_entry = tk.Entry(left)
        self.search_entry.pack(fill="x", padx=15)

        self.listbox = tk.Listbox(left)
        self.listbox.pack(fill="x", padx=15, pady=10)

        self.random_btn = tk.Button(left, text="Random Dog")
        self.random_btn.pack(pady=20)

        # RIGHT PANEL
        right = tk.Frame(main, bg="#0F172A")
        right.pack(fill="both", expand=True, padx=(20,0))

        self.image_label = tk.Label(right, bg="#0F172A")
        self.image_label.pack(pady=20)

        self.breed_label = tk.Label(right,
                                    bg="#0F172A",
                                    fg="white",
                                    font=("Segoe UI", 18, "bold"))
        self.breed_label.pack()

    # View update methods
    def update_breeds(self, breeds):
        self.listbox.delete(0, tk.END)
        for breed in breeds:
            self.listbox.insert(tk.END, breed)

    def update_image(self, breed, photo):
        self.image_label.config(image=photo)
        self.image_label.image = photo
        self.breed_label.config(text=breed)
