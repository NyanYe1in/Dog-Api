import threading
import model.model as model
import view.view as view
import threading

from tkinter import messagebox
from util.logger import logger

logger.info("Fetching random dog")
logger.error("Failed request")

class DogController:
    def __init__(self, root):
        self.model = model.DogModel()
        self.view = view.DogView(root)

        self.breeds = self.model.fetch_breeds()

        self.bind_events()
    def _safe_thread(self, func, *args):
        def wrapper():
            try:
                func(*args)
            except Exception as e:
                self.view.root.after(
                0,
                lambda: messagebox.showerror(
                    "Error",
                    str(e)
                )
            )
        threading.Thread(target=wrapper, daemon=True).start()

    def bind_events(self):
        self.view.search_entry.bind("<KeyRelease>", self.on_search)
        self.view.listbox.bind("<<ListboxSelect>>", self.on_select)
        self.view.random_btn.config(command=self.load_random)

    # --- Search ---
    def on_search(self, event):
        typed = self.view.search_entry.get().lower()
        filtered = [b for b in self.breeds if typed in b.lower()]
        self.view.update_breeds(filtered)

    # --- Select Breed ---
    def on_select(self, event):
        if not self.view.listbox.curselection():
            return

        breed = self.view.listbox.get(self.view.listbox.curselection())
        self.load_breed(breed)

    # --- Load Random ---
    def load_random(self):
        threading.Thread(
            target=self._load_random_task,
            daemon=True
        ).start()

    def _load_random_task(self):
        breed, photo = self.model.fetch_random()
        self.view.root.after(
            0,
            lambda: self.view.update_image(breed, photo)
        )

    # --- Load Breed ---
    def load_breed(self, breed):
        threading.Thread(
            target=self._load_breed_task,
            args=(breed,),
            daemon=True
        ).start()

    def _load_breed_task(self, breed):
        breed, photo = self.model.fetch_by_breed(breed)
        self.view.root.after(
            0,
            lambda: self.view.update_image(breed, photo)
        )
    