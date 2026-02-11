import tkinter as tk
import requests
from PIL import Image, ImageTk
from io import BytesIO
import threading

class Dog_api:
    def __init__(self):
        self.cache = {}

    @staticmethod
    def fetch_breed():
        try:
            url = "https://dog.ceo/api/breeds/list/all"
            data = requests.get(url).json()['message']
            return sorted([b.title() for b in data.keys()])
        except:
            return []
        
    def fetch_random(self):
        url = "https://dog.ceo/api/breeds/image/random"
        return self._fetch_image(url)
    
    def fetch_by_breed(self,breed):
        breed_api = breed.lower().replace(' ',"-")
        url = f'https://dog.ceo/api/breed/{breed_api}/images/random'

        return self._fetch_image(url,breed)
    
    def _fetch_image(self,url, breed_name = None):
        try:
            response = requests.get(url)
            data = response.json()

            image_url = data["message"]

            if not breed_name:
                breed_raw = image_url.split('/breeds/')[1].split('/')[0]
                breed_name = breed_raw.title().replace('-',' ')

            if image_url in self.cache:
                return breed_name, self.cache[image_url]

            img_data = requests.get(image_url).content
            image = Image.open(BytesIO(img_data)).resize((300, 300))
            photo = ImageTk.PhotoImage(image)

            self.cache[image_url] = photo
            return breed_name, photo
        except requests.exceptions.RequestException:
            return "Network Error", None
        except Exception:
            return "Unexpected Error", None



        
class Ui:
    
    def __init__(self,root):
        self.root = root
        self.root.title("Dog Api")
        self.root.geometry('900x500')
        self.root.configure(bg="#0F172A")

        self.api = Dog_api()
        self.breeds = self.api.fetch_breed()

        self.build_ui()

    def build_ui(self):

        main_container = tk.Frame(
            self.root,
            bg = '#0F172A'
        )
        main_container.pack(fill= 'both', expand= True, padx= 20, pady= 20)

        left_panel = tk.Frame(
            main_container,
            bg = "#111827",
            width= 250,
        )
        left_panel.pack(side= 'left',fill= 'y')
        left_panel.propagate(False)# width htrr pox dr lo tl

        tk.Label(
            left_panel,
            text= "Search Breed",
            bg="#111827",
            fg="#E5E7EB",
            font=("Segoe UI", 11, "bold"),
 
        ).pack(fill= 'x',pady=10)

        self.search_entry = tk.Entry(
            left_panel,
            font=("Segoe UI", 10)
        )
        
        self.search_entry.pack(fill='x', padx=15)
        self.search_entry.bind('<KeyRelease>',self.on_search)

        self.listbox= tk.Listbox(left_panel, height= 6,font=("Segoe UI", 10),
            relief="flat")
        self.listbox.pack(fill='x',padx=15)
        self.listbox.bind('<<ListboxSelect>>',self.on_select)


        self.btn = tk.Button(
            left_panel,
            text= "Random Dog",
            bg="#38BDF8",
            fg="#000000",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            command= self.load_random
        )
        self.btn.pack(side= 'left',anchor= 'n',padx=15,pady = 20)
        
        right_panel = tk.Frame(
            main_container,
            bg = "#0F172A"

        )
        right_panel.pack(fill='both',expand= True, padx= (20,0))

        self.title_label = tk.Label(
            right_panel,
            text= 'Dog Explorer',
            bg="#0F172A",
            fg="#E5E7EB",
            font=("Segoe UI", 18, "bold")
        ).pack(anchor="center")

        
        
        self.image_label = tk.Label(right_panel, bg="#0F172A")
        self.image_label.pack(pady=20)

        self.breed_label = tk.Label(
            right_panel,
            bg="#0F172A",
            fg="white",
            font=("Segoe UI", 18, "bold")
        )
        self.breed_label.pack()

    

    def on_search(self, event):
        typed = self.search_entry.get().lower()

        self.listbox.delete(0, tk.END)

        for breed in self.breeds:
            if typed in breed.lower():
                self.listbox.insert(tk.END, breed)

    def on_select(self, event):
        if not self.listbox.curselection():
            return

        breed = self.listbox.get(self.listbox.curselection())
        self.search_entry.delete(0, tk.END)
        self.search_entry.insert(0, breed)
        self.listbox.delete(0, tk.END)

        self.load_breed(breed)

    def load_random(self):
        self.btn.config(state="disabled", text="Loading...")
        threading.Thread(target=self._load_random_task, daemon=True).start()

    def load_breed(self, breed):
        self.btn.config(state="disabled", text="Loading...")
        threading.Thread(
            target=self._load_breed_task,
            args=(breed,),
            daemon=True
        ).start()

    def _load_random_task(self):
        breed, photo = self.api.fetch_random()
        self.root.after(0, lambda: self.update_ui(breed, photo))

    def _load_breed_task(self, breed):
        breed, photo = self.api.fetch_by_breed(breed)
        self.root.after(0, lambda: self.update_ui(breed, photo))

    def update_ui(self, breed, photo):
        if photo is None:
            self.image_label.config(image=breed)
            self.image_label.config(image='')
        
        else:
            self.image_label.config(image= photo)
            self.image_label.image = photo
            self.breed_label.config(text=breed)

        self.btn.config(state="normal", text="Random Dog")
   
def main():
    root = tk.Tk()
    Ui(root)
    root.mainloop()

if __name__ == "__main__":
    main()