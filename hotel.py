from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
# from district import Disutsho
import time
from tkinter import Label, Tk
import calendar
from datetime import datetime
import sqlite3


class Hutsho:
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

        Hotels_button = Button(fst_frame, text="Hotels", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2").place(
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
        
        self.l_back=Label(self.root,image=self.back_img).place(x=0,y=380,width=screen_width,height=425)
        
        
        
        
         # Add clock
        self.clock_label = Label(self.root, text="00:00:00", font=('Arial', 30, 'bold'), fg='white', bg='#033054')
        self.clock_label.place(x=screen_width - 200, y=screen_height - 180)
        

        # Start the clock
        self.update_time()
        
         # #variables
        self.var_dis=StringVar()
        self.var_tour=StringVar()
        self.var_hotel=StringVar()
        self.var_hotel_contact=StringVar()
        self.var_agency=StringVar()
        self.var_agency_contact=StringVar()
        
        
        
        
    
        
        
      
        
        
        
        
        self.del_but = Button(self.root,text='Clear', font=('times new roman', 20, 'bold'),cursor='hand2', fg='white', bg='#7351fc',command=self.clre)
        self.del_but.place(x=760, y=390, width=100)
        
        
        
        
        
        
        
        
        
        
        
        #search bar
        self.var_dists=StringVar()
        
        lbl_notation = Label(self.root, text='Notation : Search by disrtict. In missing information enter "-" .', font=('times new roman', 12, 'bold'),fg='red').place(x=50, y=370,width=550)
        
        lbl_dists = Label(self.root, text='  District Name : ', font=('Algerian', 18, 'bold'), fg='blue',compound=RIGHT).place(x=50, y=400,width=220)
        self.text_dists = Entry(self.root, textvariable=self.var_dists, font=('times new roman', 20, 'bold'), fg='white', bg='#b5daff')
        self.text_dists.place(x=300, y=400, width=300)
        
        self.sear_but = Button(self.root,text='Search', font=('times new roman', 18, 'bold'),cursor='hand2', fg='white', bg='#7351fc',command=self.search)
        self.sear_but.place(x=620, y=390, width=100)

        # self.clr_but = Button(self.root,text='Clear', font=('times new roman', 20, 'bold'),cursor='hand2', fg='white', bg='#7351fc')
        # self.clr_but.place(x=510, y=450, width=100)
        
        
        
        #show
        fst_show=LabelFrame(self.root,bd=2,relief=RIDGE,bg='#55e014')
        fst_show.place(x=screen_width-820,y=450,width=800,height=250)
        
        
        scrlr=Scrollbar(fst_show,orient=HORIZONTAL)
        scrlb=Scrollbar(fst_show,orient=VERTICAL)
        
        self.showtbl=ttk.Treeview(fst_show,columns=("tourist_spot","hotels","hotelcnt","agency","agencycnt"),xscrollcommand=scrlr.set,yscrollcommand=scrlb.set)
        scrlr.pack(side=BOTTOM,fill=X)
        scrlb.pack(side=RIGHT,fill=Y)
        scrlr.config(command=self.showtbl.xview)
        scrlb.config(command=self.showtbl.yview)
        
        
        
        
        # self.showtbl.heading("id",text="ID")
        # self.showtbl.heading("district",text="District Name")
        self.showtbl.heading("tourist_spot",text="Tourist Spot Name")
        self.showtbl.heading("hotels",text="Nearby Hotel")
        self.showtbl.heading("hotelcnt",text="Hotel Contact")
        self.showtbl.heading("agency",text="Agency")
        self.showtbl.heading("agencycnt",text="Agency Contact")
        self.showtbl["show"]='headings'
        
        
        # self.showtbl.column("id",width=50)
        # self.showtbl.column("district",width=200)
        self.showtbl.column("tourist_spot",width=200)
        self.showtbl.column("hotels",width=200)
        self.showtbl.column("hotelcnt",width=200)
        self.showtbl.column("agency",width=200)
        self.showtbl.column("agencycnt",width=200)
        
        self.showtbl.pack(fill=BOTH,expand=1)
        self.showtbl.bind("<ButtonRelease-1>",self.get_info)
        self.view()
        
        
    def get_info(self,kichuekta):
        r=self.showtbl.focus()
        content=self.showtbl.item(r)
        row=content["values"] 
        # print(row)
        self.var_dis.set(row[1])
        self.var_tour.set(row[2])
        self.var_hotel.set(row[3])
        self.var_hotel_contact.set(row[4])
        self.var_agency.set(row[5])
        self.var_agency_contact.set(row[6])
        
        
  
    
    
    def search(self):
            con=sqlite3.connect(database="explore_bangladesh.db")
            cur=con.cursor()
            try:
                cur.execute(f"select tourist_spot,hotels,hotelcnt from utsho  where district like '%{self.var_dists.get()}%'")
                rows=cur.fetchall()
                self.showtbl.delete(*self.showtbl.get_children())
                for row in rows:
                    self.showtbl.insert('',END,values=row)
                    
                
                      
                    
            except Exception as exe:
                messagebox.showerror('error',f"Error due to {str(exe)}")
    
    
    
    
    def clre(self):
         self.var_dis.set("")
         self.var_dists.set("")
         self.var_tour.set("")
         self.var_hotel.set("")
         self.var_hotel_contact.set("")
         self.var_agency.set("")
         self.var_agency_contact.set("")
         
    
                
                
   
                              
    
                    
                    
                    
    def view(self):
            con=sqlite3.connect(database="explore_bangladesh.db")
            cur=con.cursor()
            try:
                cur.execute("select tourist_spot,hotels,hotelcnt from utsho  order by district")
                rows=cur.fetchall()
                self.showtbl.delete(*self.showtbl.get_children())
                for row in rows:
                    self.showtbl.insert('',END,values=row)
                    
                
                      
                    
            except Exception as exe:
                messagebox.showerror('error',f"Error due to {str(exe)}")
        
        
        
        
        
        
        
        
        
        
        
        
        
        
    def add_home(self):
        from sdp1 import utsho
        new_win = Toplevel(self.root)
        utsho(new_win)    
        
    def add_admin(self):
     from ad import LoginPage  # Import the LoginPage class here to avoid circular dependency
     self.new_wina = Toplevel(self.root)
     self.new_obja = LoginPage(self.new_wina) 
     
    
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
    
    def add_about(self):
        from about import Autsho
        new_wint = Toplevel(self.root)
        Autsho(new_wint) 
    def add_tplace(self):
        from tplace import Tutsho
        new_wint = Toplevel(self.root)
        Tutsho(new_wint)  
    
        
        
        
        
        
    #exit
    def exit_app(self):
        self.root.quit() 
        self.root.destroy()



       
       





if __name__ == "__main__":
    root = Tk()
    obj = Hutsho(root)
    root.mainloop()
