from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
# from district import Disutsho
import time
from tkinter import Label, Tk
import calendar
from datetime import datetime
import sqlite3


class utsho:
    def update_time(self):
        current_time = time.strftime("%H:%M:%S") 
        self.clock_label.config(text=current_time)  
        self.root.after(1000, self.update_time)
        
    def __init__(self, root):
        self.root = root
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        self.root.geometry(f"{screen_width}x{screen_height-50}+0+0")
        self.root.title('Explore Bangladesh')
        
        
        
        #logo 
        img_logo = Image.open("logo.png").resize((60, 70), Image.LANCZOS)  # Set fixed width and height (50x50)
        self.img_logo = ImageTk.PhotoImage(img_logo)

        # Label definition inside the class
        lbl_title = Label(self.root, text='  EXPLORE BANGLADESH', font=('Algerian', 40, 'bold'), compound='left', image=self.img_logo, fg='#ff3300', bg='#ccccff')
        lbl_title.place(x=0, y=0, width=screen_width, height=70)
        
        
        #logo 
        # img_logo = Image.open('logo.png').convert("RGBA") 
        # img_logo = img_logo.resize((60, 70), Image.LANCZOS)
        # self.photo_logo=ImageTk.PhotoImage(img_logo)
        
        # self.logo = Label(self.root, image=self.photo_logo, bg='#ccccff')
        # self.logo.place(x=380,y=0,width=60,height=70)
        
        
        
        
        

        #frame
        img_frame=Frame(self.root,bd=2,relief=RIDGE,bg='white')
        img_frame.place(x=0,y=71,width=screen_width,height=200)
        
        #img1
        img1 = Image.open('frnt immage\Kuakata.jpg').convert("RGBA") 
        img1 = img1.resize((int(screen_width*.25), 200), Image.LANCZOS)
        self.photo1=ImageTk.PhotoImage(img1)
        
        self.imag1 = Label(img_frame, image=self.photo1, bg='#ccccff')
        self.imag1.place(x=0,y=0,width=int(screen_width*.25),height=200)
        
         #img2
        img2 = Image.open('frnt immage\B.jpg').convert("RGBA") 
        img2 = img2.resize((int(screen_width*.25), 200), Image.LANCZOS)
        self.photo2=ImageTk.PhotoImage(img2)
        
        self.imag2 = Label(img_frame, image=self.photo2, bg='#ccccff')
        self.imag2.place(x=int(screen_width*.25),y=0,width=int(screen_width*.25),height=200)

       
        
        # #img3
        img3 = Image.open('frnt immage\C.jpg')
        img3 = img3.resize((int(screen_width*.25), 200), Image.LANCZOS)
        self.photo3=ImageTk.PhotoImage(img3)
        
        self.imag3 = Label(img_frame, image=self.photo3, bg='#ccccff')
        self.imag3.place(x=int(screen_width*.25)*2,y=0,width=int(screen_width*.25),height=200)
        
        
         # #img4
        img4 = Image.open('frnt immage\D.jpg').convert("RGBA") 
        img4 = img4.resize((int(screen_width*.25), 200), Image.LANCZOS)
        self.photo4=ImageTk.PhotoImage(img4)
        
        self.imag4 = Label(img_frame, image=self.photo4, bg='#ccccff')
        self.imag4.place(x=int(screen_width*.25)*3,y=0,width=int(screen_width*.25),height=200)
        
        
        
        
        # # main frame
        # main_frame=Frame(self.root,bd=2,relief=RIDGE,bg='#336666')
        # main_frame.place(x=10,y=280,width=screen_width,height=600)
        
        
        
        
         #  main frame
        fst_frame=LabelFrame(self.root,bd=2,relief=RIDGE,bg='#ffffff')
        fst_frame.place(x=10,y=280,width=screen_width,height=56)
        
        
        button_width = int(screen_width * 0.115) 
        spacing = 10  

       
        num_buttons = 8

    
        total_button_width = button_width * num_buttons + spacing * (num_buttons - 1)

        start_x = (screen_width - total_button_width) // 2

        home_button = Button(fst_frame, text="Home", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2").place(
           x=start_x, y=2, width=button_width, height=50)

        Admin_button = Button(fst_frame, text="Admin", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2", command=self.add_admin).place(
             x=start_x + button_width + spacing, y=2, width=button_width, height=50)


        Tourist_Spot_button = Button(fst_frame, text="Tourist Places", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2",command=self.add_tplace).place(
            x=start_x + (button_width + spacing) * 2, y=2, width=button_width, height=50)

        Hotels_button = Button(fst_frame, text="Hotels", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2",command=self.add_hotel).place(
            x=start_x + (button_width + spacing) * 3, y=2, width=button_width, height=50)

        Photo_button = Button(fst_frame, text="Photo", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2",command=self.add_photo).place(
            x=start_x + (button_width + spacing) * 4, y=2, width=button_width, height=50)
        
        District_button = Button(fst_frame, text="District", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2",command=self.add_district).place(
            x=start_x + (button_width + spacing) * 5, y=2, width=button_width, height=50)

        Logout_button = Button(fst_frame, text="About", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2",command=self.add_about).place(
            x=start_x + (button_width + spacing) * 6, y=2, width=button_width, height=50)

        Exit_button = Button(fst_frame, text="Exit", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2",command= self.exit_app).place(
            x=start_x + (button_width + spacing) * 7, y=2, width=button_width, height=50)

        
        
        #background 
     
        
        # self.back_img=Image.open("BG11.jpg")
        # self.back_img = self.back_img.resize((int(screen_width*.25), 425), Image.LANCZOS)
        # self.back_img=ImageTk.PhotoImage(self.back_img)
        
        # self.l_back=Label(self.root,image=self.back_img).place(x=0,y=380,width=screen_width,height=425)t.placesff
        
        self.back_img=Image.open("BG1.png")
        self.back_img = self.back_img.resize((int(screen_width*.25), 425), Image.LANCZOS)
        self.back_img=ImageTk.PhotoImage(self.back_img)
        
        self.l_back=Label(self.root,image=self.back_img).place(x=600,y=380,width=screen_width,height=425)
        
        
        
        
        yp=50
        
         #  national frame
        national_frame=LabelFrame(self.root,bd=2,relief=RIDGE,bg='#000000')
        national_frame.place(x=screen_width-1200,y=370,width=int(screen_width*.30),height=600)
        
        #styling
    
        # canvas and scrollbar
        canvas = Canvas(national_frame, bg='#000000')
        scrollbar = Scrollbar(national_frame, orient="vertical", command=canvas.yview)
        canvas.configure(yscrollcommand=scrollbar.set)

        scrollbar.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)

        #  canvas with frame
        canvas_frame = Frame(canvas, bg='#000000')
        canvas.create_window((0, 0), window=canvas_frame, anchor="nw")

       
        
        
        
         # 1. National Animal: Tiger
        nimg1 = Image.open('TIGER.jpg').convert("RGBA")
        nimg1 = nimg1.resize((400, 400), Image.LANCZOS)
        self.nphoto1 = ImageTk.PhotoImage(nimg1)

        label1 = Label(canvas_frame, text="National Animal: Tiger", image=self.nphoto1, compound="top", font=("Arial", 20, "bold"), fg="#bd2020", bg='#000000')
        label1.pack(pady=20)

        # 2. National Bird: Oriental magpie-robin
        nimg2 = Image.open('DOYEL.jpg').convert("RGBA")
        nimg2 = nimg2.resize((400, 400), Image.LANCZOS)
        self.nphoto2 = ImageTk.PhotoImage(nimg2)

        label2 = Label(canvas_frame, text="National Bird: Oriental Magpie-Robin", image=self.nphoto2, compound="top", font=("Arial", 20, "bold"), fg="#bd2020", bg='#000000')
        label2.pack(pady=20)

        # 3. National Fruit: Jackfruit
        nimg3 = Image.open('Jackfruit.jpg').convert("RGBA")
        nimg3 = nimg3.resize((400, 400), Image.LANCZOS)
        self.nphoto3 = ImageTk.PhotoImage(nimg3)

        label3 = Label(canvas_frame, text="National Fruit: Jack Fruit", image=self.nphoto3, compound="top", font=("Arial", 20, "bold"), fg="#bd2020", bg='#000000')
        label3.pack(pady=20)
        
        
        # 4. National Fish: hilsha
        nimg4 = Image.open('BHilsa123.jpg').convert("RGBA")
        nimg4 = nimg4.resize((400, 400), Image.LANCZOS)
        self.nphoto4 = ImageTk.PhotoImage(nimg4)

        label4 = Label(canvas_frame, text="National Fish: Hilsa", image=self.nphoto4, compound="top", font=("Arial", 20, "bold"), fg="#bd2020", bg='#000000')
        label4.pack(pady=20)

        # Update the scrollable region to fit all content
        canvas_frame.update_idletasks()
        canvas.config(scrollregion=canvas.bbox("all"))

        
        # special
         # Add clock
        self.clock_label = Label(self.root, text="00:00:00", font=('Arial', 30, 'bold'), fg='white', bg='#033054')
        self.clock_label.place(x=screen_width - 200, y=screen_height - 180)

        # Start the clock
        self.update_time()
        
        
        
        #footer
        footer=Label(self.root,text="EXPLORE BANGLADESH \n For any advise or technical issue contact: 01865884889 \n",font=("Courier New",15,),bg="#00fff2",fg="black").pack(side=BOTTOM,fill=X)
        
        
        #total user
        self.lbl_total = Label(self.root, text="Total User : [0]", font=("goudy old style", 20),
                               bd=10, relief="ridge", bg="#0cc5eb")
        self.lbl_total.place(x=30, y=360, width=300, height=50)

        # Update the total user count
        self.update_user_count()
        
    def update_user_count(self):
        try:
            conn = sqlite3.connect("users.db")  # Connect to the database
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM users")  # Get the count of rows
            total_users = cursor.fetchone()[0]  # Fetch the count value
            conn.close()  # Close the database connection

            # Update the label with the total user count
            self.lbl_total.config(text=f"Total User : [{total_users}]")
        except sqlite3.DatabaseError as e:
            self.lbl_total.config(text="Total User : [Error]")
            print(f"Database Error: {e}")
    
     
        
        
        
        
        
        
           
       
        
    def add_admin(self):
     from ad import LoginPage  
     self.new_wina = Toplevel(self.root)
     self.new_obja = LoginPage(self.new_wina) 
     
    def add_tplace(self):
        from tplace import Tutsho
        new_wint = Toplevel(self.root)
        Tutsho(new_wint)
    def add_hotel(self):
        from hotel import Hutsho
        new_win = Toplevel(self.root)
        Hutsho(new_win)    
        
    def add_photo(self):
        from phto import Putsho 
        self.new_winp = Toplevel(self.root)
        self.new_objp = Putsho(self.new_winp) 
                  
    def add_district(self):
        from district import Disutsho,DetailApp  
        self.new_win = Toplevel(self.root)
        self.new_obj = Disutsho(self.new_win)
    
    def add_about(self):
        from about import Autsho
        new_wint = Toplevel(self.root)
        Autsho(new_wint)     
    
        
        
        
        
        
    #exit
    def exit_app(self):
        self.root.quit() 
        self.root.destroy()



       
       





if __name__ == "__main__":
    root = Tk()
    obj = utsho(root)
    root.mainloop()
