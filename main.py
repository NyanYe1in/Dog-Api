import tkinter as tk
import controller.controller as controller
def main():
    root = tk.Tk()
    controller.DogController(root)
    root.mainloop()

if __name__ == "__main__":
    main()
