from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk





class LoginPage:
    def __init__(self, root):
        self.root = root
        self.root.title("Login")
        self.root.geometry("400x400")
        
        # Background Image (corrected resizing and placement)
        self.back_img1 = Image.open("logo.png")  # Adjust path to your image
        self.back_img1 = self.back_img1.resize((400, 400), Image.LANCZOS)  # Resize the image to fit the window
        self.back_img1 = ImageTk.PhotoImage(self.back_img1)
        
        self.l_back1 = Label(self.root, image=self.back_img1)
        self.l_back1.place(x=0, y=0, width=400, height=400)  # Placing it at the top of the window
        
        # Title label
        title_label = Label(self.root, text="Enter Password", font=("Arial", 16, "bold"), bg="white")
        title_label.pack(pady=20)
        
        # Password entry field
        self.password_entry = Entry(self.root, show="*", font=("Arial", 14))
        self.password_entry.pack(pady=10, padx=20)
        
        # Login button
        login_button = Button(self.root, text="Login", font=("Arial", 14), command=self.check_password)
        login_button.pack(pady=10)
        
    def check_password(self):
        correct_password = "1512827213"
        
        # Get entered password
        entered_password = self.password_entry.get()
        
        if entered_password == correct_password:
            # Close login window
            self.root.destroy()
            
            # Open the main application window
            root = Tk()
            app = Autsho(root)
            root.mainloop()
        else:
            # Show error message if password is incorrect
            messagebox.showerror("Error", "Incorrect password. Please try again.")



class Autsho:
    def __init__(self, root):
        self.root = root
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        self.root.geometry(f"{screen_width}x{screen_height-50}+0+0")
        self.root.title('Explore Bangladesh')
        
        
        
            
        #logo 
        # img_logo = Image.open('logo.png').convert("RGBA") 
        # img_logo = img_logo.resize((60, 70), Image.LANCZOS)
        # self.photo_logo=ImageTk.PhotoImage(img_logo)
        
        # self.logo = Label(self.root, image=self.photo_logo, bg='#ccccff')
        # self.logo.place(x=380,y=0,width=60,height=70)
        
        # Logo
        img_logo = Image.open("logo.png").resize((60, 70), Image.LANCZOS)  
        self.img_logo = ImageTk.PhotoImage(img_logo)
        
        # Title label
        lbl_title = Label(self.root, text='  EXPLORE BANGLADESH', font=('Algerian', 40, 'bold'), compound='left', image=self.img_logo, fg='#ff3300', bg='#ccccff')
        lbl_title.place(x=0, y=0, width=screen_width, height=70)
        
        
        
         # # main frame
        # main_frame=Frame(self.root,bd=2,relief=RIDGE,bg='#336666')
        # main_frame.place(x=10,y=280,width=screen_width,height=600)
        
        # Frame for images
        img_frame = Frame(self.root, bd=2, relief=RIDGE, bg='white')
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
        fst_frame = LabelFrame(self.root, bd=2, relief=RIDGE, bg='#55e014')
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

        Exit_button = Button(fst_frame, text="Exit", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2",command= self.exit_app).place(
            x=start_x + (button_width + spacing) * 7, y=2, width=button_width, height=50)

        
        # Background Image
        self.back_img = Image.open("BG3.png")
        self.back_img = self.back_img.resize((int(screen_width * .25), 425), Image.LANCZOS)
        self.back_img = ImageTk.PhotoImage(self.back_img)
        self.l_back = Label(self.root, image=self.back_img)
        self.l_back.place(x=500, y=380, width=screen_width, height=425)
        
        
        
        #update
        
        
        
        
        
        
        
        
        
        
        # Footer
        footer = Label(self.root, text="EXPLORE BANGLADESH \n For any advise or technical issue contact: 01865884889 \n", font=("Courier New", 15,), bg="#00fff2", fg="black")
        footer.pack(side=BOTTOM, fill=X)
        
        
        
        
    #exit
    def exit_app(self):
        self.root.quit() 
        self.root.destroy()


if __name__ == "__main__":
    # Start with the login page
    login_root = Tk()
    login_page = LoginPage(login_root)
    login_root.mainloop()
