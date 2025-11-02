from tkinter import *
from PIL import Image, ImageTk

class LoginPage:
    def open_main_window(self):
        main_root = Tk()
        main_root.title("Explore Bangladesh")

        screen_width = main_root.winfo_screenwidth()
        screen_height = main_root.winfo_screenheight()
        main_root.geometry(f"{screen_width}x{screen_height-50}+0+0")
        
        # Logo
        img_logo = Image.open("logo.png").resize((60, 70), Image.LANCZOS)
        self.img_logo = ImageTk.PhotoImage(img_logo)
        
        # Title label
        lbl_title = Label(main_root, text='  EXPLORE BANGLADESH', font=('Algerian', 40, 'bold'), compound='left', image=self.img_logo, fg='#ff3300', bg='#ccccff')
        lbl_title.place(x=0, y=0, width=screen_width, height=70)
        
        # Frame for images
        img_frame = Frame(main_root, bd=2, relief=RIDGE, bg='white')
        img_frame.place(x=0, y=71, width=screen_width, height=200)
        
        # Image 1
        img1 = Image.open('frnt immage/Kuakata.jpg').convert("RGBA")
        img1 = img1.resize((int(screen_width * .25), 200), Image.LANCZOS)
        self.photo1 = ImageTk.PhotoImage(img1)
        self.imag1 = Label(img_frame, image=self.photo1, bg='#ccccff')
        self.imag1.place(x=0, y=0, width=int(screen_width * .25), height=200)
        
        # Image 2
        img2 = Image.open('frnt immage/B.jpg').convert("RGBA") 
        img2 = img2.resize((int(screen_width * .25), 200), Image.LANCZOS)
        self.photo2 = ImageTk.PhotoImage(img2)
        self.imag2 = Label(img_frame, image=self.photo2, bg='#ccccff')
        self.imag2.place(x=int(screen_width * .25), y=0, width=int(screen_width * .25), height=200)
        
        # Image 3
        img3 = Image.open('frnt immage/C.jpg')
        img3 = img3.resize((int(screen_width * .25), 200), Image.LANCZOS)
        self.photo3 = ImageTk.PhotoImage(img3)
        self.imag3 = Label(img_frame, image=self.photo3, bg='#ccccff')
        self.imag3.place(x=int(screen_width * .25) * 2, y=0, width=int(screen_width * .25), height=200)
        
        # Image 4
        img4 = Image.open('frnt immage/D.jpg').convert("RGBA") 
        img4 = img4.resize((int(screen_width * .25), 200), Image.LANCZOS)
        self.photo4 = ImageTk.PhotoImage(img4)
        self.imag4 = Label(img_frame, image=self.photo4, bg='#ccccff')
        self.imag4.place(x=int(screen_width * .25) * 3, y=0, width=int(screen_width * .25), height=200)
        
        # Navigation frame with buttons
        fst_frame = LabelFrame(main_root, bd=2, relief=RIDGE, bg='#55e014')
        fst_frame.place(x=10, y=280, width=screen_width, height=56)
        
        button_width = int(screen_width * 0.115) 
        spacing = 10
        num_buttons = 8
        total_button_width = button_width * num_buttons + spacing * (num_buttons - 1)
        start_x = (screen_width - total_button_width) // 2

        home_button = Button(fst_frame, text="Home", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2").place(
            x=start_x, y=2, width=button_width, height=50)

        Admin_button = Button(fst_frame, text="Admin", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2").place(
            x=start_x + button_width + spacing, y=2, width=button_width, height=50)

        Tourist_Spot_button = Button(fst_frame, text="Tourist Places", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2").place(
            x=start_x + (button_width + spacing) * 2, y=2, width=button_width, height=50)

        Hotels_button = Button(fst_frame, text="Hotels", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2").place(
            x=start_x + (button_width + spacing) * 3, y=2, width=button_width, height=50)

        Photo_button = Button(fst_frame, text="Photo", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2").place(
            x=start_x + (button_width + spacing) * 4, y=2, width=button_width, height=50)
        
        District_button = Button(fst_frame, text="District", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2").place(
            x=start_x + (button_width + spacing) * 5, y=2, width=button_width, height=50)

        Logout_button = Button(fst_frame, text="Log Out", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2").place(
            x=start_x + (button_width + spacing) * 6, y=2, width=button_width, height=50)

        Exit_button = Button(fst_frame, text="Exit", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2", command=self.exit_app).place(
            x=start_x + (button_width + spacing) * 7, y=2, width=button_width, height=50)

        # Background Image
        self.back_img = Image.open("BG3.png")
        self.back_img = self.back_img.resize((int(screen_width * .25), 425), Image.LANCZOS)
        self.back_img = ImageTk.PhotoImage(self.back_img)
        self.l_back = Label(main_root, image=self.back_img)
        self.l_back.place(x=500, y=380, width=screen_width, height=425)
        
        
        #variables
        self.var_dis=StringVar()
        self.var_tour=StringVar()
        self.var_hotel=StringVar()
        self.var_hotel_contact=StringVar()
        
        
        
        
        #widget
        lbl_dis = Label(main_root, text='District Name :', font=('Algerian', 20, 'bold'), fg='white', bg='#033054',compound=RIGHT).place(x=60, y=380,width=270)
        lbl_tourist = Label(main_root, text='Tourist Spot :', font=('Algerian', 20, 'bold'), fg='white', bg='#033054',compound=RIGHT).place(x=60, y=420,width=270)
        lbl_hotels = Label(main_root, text='Hotel :', font=('Algerian', 20, 'bold'), fg='white', bg='#033054',compound=RIGHT).place(x=60, y=460,width=270)
        lbl_hotels_contact = Label(main_root, text='Hotel Contact:', font=('Algerian', 20, 'bold'), fg='white', bg='#033054',compound=RIGHT).place(x=60, y=500,width=270)
        
        
        
        self.text_dis = Entry(main_root, textvariable=self.var_dis, font=('times new roman', 20, 'bold'), fg='white', bg='#b5daff')
        self.text_dis.place(x=350, y=380, width=300)

        self.text_tourist = Entry(main_root, textvariable=self.var_tour, font=('times new roman', 20, 'bold'), fg='white', bg='#b5daff')
        self.text_tourist.place(x=350, y=420, width=300)

        self.text_hotels = Entry(main_root, textvariable=self.var_hotel, font=('times new roman', 20, 'bold'), fg='white', bg='#b5daff')
        self.text_hotels.place(x=350, y=460, width=300)
        
        self.text_hotels_contact = Entry(main_root, textvariable=self.var_hotel_contact, font=('times new roman', 20, 'bold'), fg='white', bg='#b5daff')
        self.text_hotels_contact.place(x=350, y=500, width=300)
        
        
        #butt
        self.sv_but = Button(main_root,text='Save', font=('times new roman', 20, 'bold'), fg='white', bg='#7351fc')
        self.sv_but.place(x=140, y=600, width=100)

        self.up_but = Button(main_root,text='Update',  font=('times new roman', 20, 'bold'), fg='white', bg='#7351fc')
        self.up_but.place(x=250, y=600, width=100)

        self.del_but = Button(main_root,text='Delete', font=('times new roman', 20, 'bold'), fg='white', bg='#7351fc')
        self.del_but.place(x=360, y=600, width=100)
        
        self.clr_but = Button(main_root,text='Clear', font=('times new roman', 20, 'bold'), fg='white', bg='#7351fc')
        self.clr_but.place(x=470, y=600, width=100)
        
        
        
        
        
        
        
        
        # Footer
        footer = Label(main_root, text="EXPLORE BANGLADESH \n For any advice or technical issue contact: 01865884889 \n", font=("Courier New", 15,), bg="#00fff2", fg="black")
        footer.pack(side=BOTTOM, fill=X)
        
        main_root.mainloop()

    def exit_app(self):
        self.root.quit() 
        self.root.destroy()

if __name__ == "__main__":
    # Directly open the main window
    app = LoginPage()
    app.open_main_window()
