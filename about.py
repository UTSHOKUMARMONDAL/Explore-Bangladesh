from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
# from district import Disutsho
import time
from tkinter import Label, Tk
import calendar
from datetime import datetime
import sqlite3


class Autsho:
    def update_time(self):
        current_time = time.strftime("%H:%M:%S")  # Format the time
        self.clock_label.config(text=current_time)  # Update the clock label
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
        fst_frame=LabelFrame(self.root,bd=2,relief=RIDGE,bg='#55e014')
        fst_frame.place(x=10,y=280,width=screen_width,height=56)
        
        
        button_width = int(screen_width * 0.115) 
        spacing = 10  

       
        num_buttons = 8

    
        total_button_width = button_width * num_buttons + spacing * (num_buttons - 1)

        start_x = (screen_width - total_button_width) // 2

        home_button = Button(fst_frame, text="Home", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2",command=self.add_home).place(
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

        Logout_button = Button(fst_frame, text="About", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2").place(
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
        
        
        
        # lbl_dis = Label(self.root, text='Team Shippuden :', font=('Algerian', 20, 'bold'), fg='white', bg='#033054',compound=RIGHT).place(x=60, y=420,width=270)
        
        
        
        # img11 = Image.open('utsho.jpg').convert("RGBA") 
        # img11 = img11.resize((int(screen_width*.25), 200), Image.LANCZOS)
        # self.photo11=ImageTk.PhotoImage(img11)
        
        # self.imag11 = Label(self.root, image=self.photo11, bg='#ccccff')
        # self.imag11.place(x=50,y=480,width=int(screen_width*.25)-60,height=200)
        # lbl_disu = Label(self.root, text='Team Leader :', font=('Algerian', 20, 'bold'), fg='white', bg='#fda123',compound=RIGHT).place(x=60, y=600,width=270)
        # lbl_disun = Label(self.root, text='Utsho Kumar Mondal', font=('Algerian', 20, 'bold'), fg='white', bg='#fda123',compound=RIGHT).place(x=60, y=640,width=330)
        
        
        # img21 = Image.open('m.jpg').convert("RGBA") 
        # img21 = img21.resize((int(screen_width*.20), 150), Image.LANCZOS)
        # self.photo21=ImageTk.PhotoImage(img21)
        
        # self.imag12 = Label(self.root, image=self.photo21, bg='#ccccff')
        # self.imag12.place(x=530,y=480,width=int(screen_width*.25)-80,height=180)
        # lbl_dism = Label(self.root, text='Al Mamun Shikder ', font=('Algerian', 18, 'bold'), fg='white', bg='#033054',compound=RIGHT).place(x=550, y=620,width=300)
        
        # img31 = Image.open('s.jpg').convert("RGBA") 
        # img31 = img31.resize((int(screen_width*.20), 150), Image.LANCZOS)
        # self.photo31=ImageTk.PhotoImage(img31)
        
        # self.imag31 = Label(self.root, image=self.photo31, bg='#ccccff')
        # self.imag31.place(x=880,y=480,width=int(screen_width*.25)-80,height=180)
        # lbl_diss = Label(self.root, text='Kazi Sajjad hossain :', font=('Algerian', 18, 'bold'), fg='white', bg='#033054',compound=RIGHT).place(x=930, y=620,width=320)
        
        # img41 = Image.open('a.jpg').convert("RGBA") 
        # img41 = img41.resize((int(screen_width*.20), 150), Image.LANCZOS)
        # self.photo41=ImageTk.PhotoImage(img41)
        
        # self.imag41 = Label(self.root, image=self.photo41, bg='#ccccff')
        # self.imag41.place(x=screen_width-300,y=480,width=int(screen_width*.25)-68,height=180)
        # lbl_disa = Label(self.root, text='ABIR hossain :', font=('Algerian', 20, 'bold'), fg='white', bg='#fda123',compound=RIGHT).place(x=1250, y=620,width=270)
       

        yp=50
        
         #  national frame
        national_frame=LabelFrame(self.root,bd=2,relief=RIDGE,bg='#000000')
        national_frame.place(x=0,y=370,width=int(screen_width*.70),height=500)
        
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

       
        
        
        
        label1111 = Label(
                canvas_frame,
                text="Supervisor  ",
                
                compound="left",
                font=("Arial", 30, "bold"),
                fg="#abcdef",
                bg="#000000"
            )
        label1111.pack(pady=20)
        
        nimg1 = Image.open('sir.jpg').convert("RGBA")
        nimg1 = nimg1.resize((400, 400), Image.LANCZOS)
        self.nphoto1 = ImageTk.PhotoImage(nimg1)

        label1 = Label(canvas_frame, text="Samin Yasar", image=self.nphoto1, compound="top", font=("Arial", 20, "bold"), fg="#bd2020", bg='#000000')
        label1.pack(pady=2)
        
        label111 = Label(
                canvas_frame,
                text="Lecturer, Depertment of CSE ,BUBT ",  # Label text
                
                compound="left",  # Place text above image
                font=("Arial", 10, "bold"),  # Font style
                fg="#00ff44",  # Text color
                bg="#000000"  # Background color
            )
        label111.pack(pady=2)
        
        
        
        label1111 = Label(
                canvas_frame,
                text="Team Shippuden ",
                
                compound="left",
                font=("Arial", 30, "bold"),
                fg="#abcdff",
                bg="#000000"
            )
        label1111.pack(pady=20)
        
    
        
        nimg22 = Image.open('utsho.jpg').convert("RGBA")
        nimg22 = nimg22.resize((400, 400), Image.LANCZOS)
        self.nphoto22 = ImageTk.PhotoImage(nimg22)

        label22 = Label(canvas_frame, text="Team Leader: Utsho Kumar Mondal", image=self.nphoto22, compound="top", font=("Arial", 20, "bold"), fg="#00ff44", bg='#000000')
        label22.pack(pady=20)

        
        
        
        

        
        image_frame = Frame(canvas_frame, bg='#000000')
        image_frame.pack(side="top", pady=20)  # This will hold all images in a horizontal line

        # First Image (using 'a.jpg')
        nimg11 = Image.open('s.jpg').convert("RGBA")
        nimg11 = nimg11.resize((400, 400), Image.LANCZOS)
        self.nphoto11 = ImageTk.PhotoImage(nimg11)

        label111 = Label(image_frame, text="Member 1: kazi sajjad", image=self.nphoto11, compound="top", font=("Arial", 10, "bold"), fg="#bd2020", bg='#000000')
        label111.pack(side="left", padx=10)  

#        Second Image (using 'a.jpg')
        nimg2 = Image.open('a.jpg').convert("RGBA")
        nimg2 = nimg2.resize((400, 400), Image.LANCZOS)
        self.nphoto2 = ImageTk.PhotoImage(nimg2)

        label2 = Label(image_frame, text="Member 2: abir", image=self.nphoto2, compound="top", font=("Arial", 10, "bold"), fg="#00ff44", bg='#000000')
        label2.pack(side="left", padx=10)  


        nimg = Image.open('m.jpg').convert("RGBA")
        nimg = nimg.resize((400, 400), Image.LANCZOS)
        self.nphoto = ImageTk.PhotoImage(nimg)

        label3 = Label(image_frame, text="Member 3: almamun", image=self.nphoto, compound="top", font=("Arial", 10, "bold"), fg="#abcdef", bg='#000000')
        label3.pack(side="left", padx=10) 

        

        
        canvas_frame.update_idletasks()
        canvas.config(scrollregion=canvas.bbox("all"))


        
        
        self.clock_label = Label(self.root, text="00:00:00", font=('Arial', 30, 'bold'), fg='white', bg='#033054')
        self.clock_label.place(x=screen_width - 200, y=screen_height - 180)

        
        self.update_time()
        
        
        
        #footer
        footer=Label(self.root,text="EXPLORE BANGLADESH \n For any advise or technical issue contact: 01865884889 \n",font=("Courier New",15,),bg="#00fff2",fg="black").pack(side=BOTTOM,fill=X)
        
        
       

        
   
        
        
        
        
        
    def add_home(self):
        from sdp1 import utsho
        new_win = Toplevel(self.root)
        utsho(new_win)   
        
    def add_admin(self):
     from ad import LoginPage  # Import the LoginPage class here to avoid circular dependency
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
        from phto import Putsho  # Import here to avoid circular dependency
        self.new_winp = Toplevel(self.root)
        self.new_objp = Putsho(self.new_winp) 
                  
    def add_district(self):
        from district import Disutsho,DetailApp  # Import here to avoid circular dependency
        self.new_win = Toplevel(self.root)
        self.new_obj = Disutsho(self.new_win)
        
        
    


        
        
    
    
    
        
         
    
        
        
        
        
        
    #exit
    def exit_app(self):
        self.root.quit() 
        self.root.destroy()



       
       





if __name__ == "__main__":
    root = Tk()
    obj = Autsho(root)
    root.mainloop()
