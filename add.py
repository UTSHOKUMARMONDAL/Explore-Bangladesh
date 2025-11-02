from tkinter import *
from PIL import Image, ImageTk

class LoginPage:
    def __init__(self, root):
        self.root = root
        self.root.title("Explore Bangladesh")
        
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        self.root.geometry(f"{screen_width}x{screen_height-50}+0+0")

        # Logo
        img_logo = Image.open("logo.png").resize((60, 70), Image.LANCZOS)
        self.img_logo = ImageTk.PhotoImage(img_logo)

        # Title label
        lbl_title = Label(self.root, text='  EXPLORE BANGLADESH', font=('Algerian', 40, 'bold'), compound='left', image=self.img_logo, fg='#ff3300', bg='#ccccff')
        lbl_title.place(x=0, y=0, width=screen_width, height=70)

        # Frame for images
        img_frame = Frame(self.root, bd=2, relief=RIDGE, bg='white')
        img_frame.place(x=0, y=71, width=screen_width, height=200)

        # Adding images
        self.add_image(img_frame, 'frnt immage/Kuakata.jpg', 0, screen_width)
        self.add_image(img_frame, 'frnt immage/B.jpg', 1, screen_width)
        self.add_image(img_frame, 'frnt immage/C.jpg', 2, screen_width)
        self.add_image(img_frame, 'frnt immage/D.jpg', 3, screen_width)

        # Navigation frame with buttons
        fst_frame = LabelFrame(self.root, bd=2, relief=RIDGE, bg='#55e014')
        fst_frame.place(x=10, y=280, width=screen_width, height=56)

        # Adding buttons
        self.create_buttons(fst_frame, screen_width)

        # Footer
        footer = Label(self.root, text="EXPLORE BANGLADESH \n For any advice or technical issue contact: 01865884889 \n", font=("Courier New", 15,), bg="#00fff2", fg="black")
        footer.pack(side=BOTTOM, fill=X)

    def add_image(self, frame, image_path, position, screen_width):
        img = Image.open(image_path).resize((int(screen_width * .25), 200), Image.LANCZOS)
        photo = ImageTk.PhotoImage(img)
        label = Label(frame, image=photo, bg='#ccccff')
        label.image = photo  # Keep a reference
        label.place(x=position * int(screen_width * .25), y=0, width=int(screen_width * .25), height=200)

    def create_buttons(self, frame, screen_width):
        button_width = int(screen_width * 0.115)
        spacing = 10
        num_buttons = 8
        total_button_width = button_width * num_buttons + spacing * (num_buttons - 1)
        start_x = (screen_width - total_button_width) // 2

        buttons = [
            ("Home", self.add_home),
            ("Admin", None),
            ("Tourist Places", None),
            ("Hotels", None),
            ("Photo", self.add_photo),
            ("District", self.add_district),
            ("Log Out", None),
            ("Exit", self.exit_app),
        ]

        for idx, (text, command) in enumerate(buttons):
            Button(frame, text=text, font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2",
                   command=command).place(
                x=start_x + (button_width + spacing) * idx, y=2, width=button_width, height=50)

    def add_home(self):
        from sdp1 import utsho  # Importing home page
        new_win = Toplevel(self.root)
        utsho(new_win)

    def add_district(self):
        from district import Disutsho  # Importing district page
        new_win = Toplevel(self.root)
        Disutsho(new_win)

    def add_photo(self):
        from phto import Putsho  # Importing photo page
        new_win = Toplevel(self.root)
        Putsho(new_win)

    def exit_app(self):
        self.root.quit()
        self.root.destroy()


if __name__ == "__main__":
    root = Tk()
    app = LoginPage(root)
    root.mainloop()
