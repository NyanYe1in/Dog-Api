import tkinter as tk
import requests
from PIL import Image, ImageTk
from io import BytesIO
import threading

class Dog_api:
    def __init__(self, url):
        self.url = url
        self.cache = {}
    def fetch_breed():
        url = "https://dog.ceo/api/breeds/list/all"
        data = requests.get(url).json()['message']
        return sorted([b.title() for b in data.keys()])
    def fetch_dog(self):
        response = requests.get(self.url)
        data = response.json()

        image_url = data["message"]
       
        breed_raw = image_url.split('/breeds/')[1].split('/')[0]
        breed_name = breed_raw.title().replace('-',' ')

        if image_url in self.cache:
            photo = self.cache[image_url]

        else:
            img_response = requests.get(image_url)
            image_data = img_response.content

            image = Image.open(BytesIO(image_data))
            image = image.resize((300, 300))
            photo = ImageTk.PhotoImage(image)

            self.cache[image_url] = photo

        return breed_name, photo
        
    def image_loader(self, label,text_w,root):
        
        def task():
            breed_name, photo = self.fetch_dog()

            root.after(0, lambda: self._update_ui(label,text_w,breed_name,photo))

        threading.Thread(target= task, daemon= True).start()
    def _update_ui(self,label,text_w,breed_name,photo):
        text_w.config(state= 'normal')
        text_w.delete("1.0", tk.END)
        
        text_w.tag_configure("center", justify="center")
        text_w.insert("1.0", breed_name, "center")
        
        text_w.config(state = 'disabled')
        # load image

        
        label.config(image=photo)
        label.image = photo  # keep reference



        
class Ui:
    
    def __init__(self,root):
        self.root = root
        self.root.title("Dog Api")
        self.root.geometry('1000x500')

        self.random_url = 'https://dog.ceo/api/breeds/image/random'
        #self.search_url = f'https://dog.ceo/api/breed/{self.dog}/images/random'

        main_frame = tk.Frame(
            root,
            bg = '#000000',
            bd = 2
        )
        main_frame.pack(fill='both',expand= True, padx=2,pady=2)

        main_container = tk.Frame(
            main_frame,
            relief= 'sunken'
        )
        main_container.pack(fill= 'both', expand= True, padx= 3, pady= 3)

        left_panel = tk.Frame(
            main_container,
            bg = "#FF3B3B",
            width= 250,
            bd = 2
        )
        left_panel.pack(side= 'left',fill= 'y', padx= 1, pady= 1)
        left_panel.propagate(False)# width htrr pox dr lo tl

        tk.Label(
            left_panel,
            text= "Menu`",
            font= ("Courier New", 10, "bold"),
            padx= 10,
            pady= 1
        ).pack(fill= 'x')

        search_section = tk.Frame(left_panel, bg = '#2F01FF')
        search_section.pack(fill= 'x',padx= 4, pady= 4)

        tk.Label(
            search_section,
            text= 'SEARCH',
            font= ('Courier New', 10, 'bold'),
            bg = '#2F01FF',
            fg = "#FFFFFF"
        ).pack(anchor= 'w', pady= (0,5))

        self.search_entry = tk.Entry(search_section,
                                     font = ("Courier New", 10, 'bold'),
                                     relief='sunken')
        self.search_entry.pack(fill='x',pady=5)

        right_panel = tk.Frame(
            main_container,
            bg = "#2F01FF"

        )
        right_panel.pack(fill='both',expand= True, padx= 2, pady= 2)

        tk.Label(
            right_panel,
            text= 'WELCOME TO DOG API',
            padx= 5,
            pady = 5
        ).pack(padx= 1, pady= 1)

        url = Dog_api(self.random_url)
        
        label = tk.Label(right_panel)
        label.pack(pady=10)

        text_w = tk.Text(right_panel,
                         
                         font= ('Courier New',20,'bold'),
                         fg = "#FFFFFF",
                         wrap= 'word',
                         height= 3,
                         bg = '#2F01FF',
                         relief= 'solid',bd=0 )
        text_w.pack(fill='x',pady = 5)

        btn = tk.Button(
            left_panel,
            text= "Random Dog",
            command= lambda: url.image_loader(label,text_w,self.root)
        )
        btn.pack(side= 'left',anchor= 'n',padx=4,pady = 10)
        
def main():
    root = tk.Tk()
    Ui(root)
    root.mainloop()

if __name__ == "__main__":
    main()