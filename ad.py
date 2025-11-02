from tkinter import *
from tkinter import ttk,messagebox
from PIL import Image, ImageTk
import time
from tkinter import Label, Tk
import calendar
from datetime import datetime
import sqlite3

class LoginPage:
    def __init__(self, root):
        self.root = root
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()

        # Setting the window size to a quarter of the screen width and height
        self.root.geometry(f"{int(screen_width)}x{int(screen_height)}+0+0")
        self.root.title('Explore Bangladesh')
        
        # #bg
        # self.bg_img = Image.open("logo.png")  # Replace with your image path
        # self.bg_img = self.bg_img.resize((int(screen_width / 4), int(screen_height / 4 - 50)), Image.LANCZOS)
        # self.bg_photo = ImageTk.PhotoImage(self.bg_img)

        # Password verification frame setup
        self.password_frame = Frame(self.root, bg='#f0f0f0')
        self.password_frame.place(x=0, y=0, width=screen_width , height=screen_height )
        
        #bg
        self.back_img=Image.open("logo.png")
        self.back_img = self.back_img.resize((screen_width, screen_height), Image.LANCZOS)

        self.back_img=ImageTk.PhotoImage(self.back_img)
        
        self.l_back=Label(self.password_frame,image=self.back_img).place(x=0,y=0,width=screen_width ,height=screen_height)

        # Password label
        self.password_label = Label(self.password_frame, text="Enter Password:", font=('Algerian', 20, 'bold'), fg='black', bg='#f0f0f0')
        # Adjust label position with better alignment
        self.password_label.place(x=100, y=30+100)  # Adjust the X and Y position to give more space for other widgets

        # Password input field
        self.password_entry = Entry(self.password_frame, font=('times new roman', 20, 'bold'), show="*", fg='black', bg='#b5daff')
        # Adjust width and position according to the frame size
        self.password_entry.place(x=100, y=90+100, width=250)

        # Submit button
        self.submit_button = Button(self.password_frame, text="Submit", font=('times new roman', 20, 'bold'), fg='white', bg='#1e85eb', command=self.verify_password)
        # Adjust width and position of button
        self.submit_button.place(x=100, y=150+100, width=100, height=40)

        
        self.error_label = Label(self.password_frame, text="", font=('times new roman', 16, 'bold'), fg='red', bg='#f0f0f0')
        
        self.error_label.place(x=100, y=200+100)

        
       
        self.main_frame = None
        self.password = "151282"  

    def verify_password(self):
        entered_password = self.password_entry.get()
        if entered_password == self.password:
            self.error_label.config(text="Password Correct. Access Granted.", fg="green")
            self.create_main_frame() 
            self.password_frame.place_forget() 
        else:
            self.error_label.config(text="Incorrect Password. Please try again.", fg="red")
    

    def update_time(self):
        current_time = time.strftime("%H:%M:%S")  
        self.clock_label.config(text=current_time) 
        self.root.after(1000, self.update_time) 




        
        
        
        
    def create_main_frame(self):
        # Now we can create the main page content
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()

        # Logo
        img_logo = Image.open("logo.png").resize((60, 70), Image.LANCZOS)
        self.img_logo = ImageTk.PhotoImage(img_logo)

        # Title label
        lbl_title = Label(self.root, text='  EXPLORE BANGLADESH', font=('Algerian', 40, 'bold'), compound='left', image=self.img_logo, fg='#ff3300', bg='#ccccff')
        lbl_title.place(x=0, y=0, width=screen_width, height=70)
        
        
        

        # Frame for images
        img_frame = Frame(self.root, bd=2, relief=RIDGE, bg='white')
        img_frame.place(x=0, y=71, width=screen_width, height=200)
        
        img1 = Image.open('frnt immage/Kuakata.jpg').convert("RGBA") 
        img1 = img1.resize((int(screen_width * 0.25), 200), Image.LANCZOS)
        self.photo1 = ImageTk.PhotoImage(img1)
        self.imag1 = Label(img_frame, image=self.photo1, bg='#ccccff')
        self.imag1.place(x=0, y=0, width=int(screen_width * 0.25), height=200)
        
        img2 = Image.open('frnt immage/B.jpg').convert("RGBA")
        img2 = img2.resize((int(screen_width * 0.25), 200), Image.LANCZOS)
        self.photo2 = ImageTk.PhotoImage(img2)
        self.imag2 = Label(img_frame, image=self.photo2, bg='#ccccff')
        self.imag2.place(x=int(screen_width * 0.25), y=0, width=int(screen_width * 0.25), height=200)
        
        img3 = Image.open('frnt immage/C.jpg')
        img3 = img3.resize((int(screen_width * 0.25), 200), Image.LANCZOS)
        self.photo3 = ImageTk.PhotoImage(img3)
        self.imag3 = Label(img_frame, image=self.photo3, bg='#ccccff')
        self.imag3.place(x=int(screen_width * 0.25) * 2, y=0, width=int(screen_width * 0.25), height=200)

        img4 = Image.open('frnt immage/D.jpg').convert("RGBA")
        img4 = img4.resize((int(screen_width * 0.25), 200), Image.LANCZOS)
        self.photo4 = ImageTk.PhotoImage(img4)
        self.imag4 = Label(img_frame, image=self.photo4, bg='#ccccff')
        self.imag4.place(x=int(screen_width * 0.25) * 3, y=0, width=int(screen_width * 0.25), height=200)

        # Button Frame
        fst_frame = LabelFrame(self.root, bd=2, relief=RIDGE, bg='#55e014')
        fst_frame.place(x=10, y=280, width=screen_width, height=56)
        
        button_width = int(screen_width * 0.115) 
        spacing = 10  
        num_buttons = 8
        total_button_width = button_width * num_buttons + spacing * (num_buttons - 1)
        start_x = (screen_width - total_button_width) // 2

        # Buttons
        home_button = Button(fst_frame, text="Home", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2", command=self.add_home)
        home_button.place(x=start_x, y=2, width=button_width, height=50)

        Admin_button = Button(fst_frame, text="Admin", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2")
        Admin_button.place(x=start_x + button_width + spacing, y=2, width=button_width, height=50)

        Tourist_Spot_button = Button(fst_frame, text="Tourist Places", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2",command=self.add_tplace)
        Tourist_Spot_button.place(x=start_x + (button_width + spacing) * 2, y=2, width=button_width, height=50)

        Hotels_button = Button(fst_frame, text="Hotels", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2",command=self.add_hotel)
        Hotels_button.place(x=start_x + (button_width + spacing) * 3, y=2, width=button_width, height=50)

        Photo_button = Button(fst_frame, text="Photo", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2", command=self.add_photo)
        Photo_button.place(x=start_x + (button_width + spacing) * 4, y=2, width=button_width, height=50)
        
        District_button = Button(fst_frame, text="District", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2", command=self.add_district)
        District_button.place(x=start_x + (button_width + spacing) * 5, y=2, width=button_width, height=50)

        Logout_button = Button(fst_frame, text="About", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2",command=self.add_about)
        Logout_button.place(x=start_x + (button_width + spacing) * 6, y=2, width=button_width, height=50)

        Exit_button = Button(fst_frame, text="Exit", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2", command=self.exit_app)
        Exit_button.place(x=start_x + (button_width + spacing) * 7, y=2, width=button_width, height=50)
        
        
        # Calendar widget
        # self.calendar = Calendar(self.root, selectmode='day', year=2024, month=11, day=24)
        # self.calendar.place(x=screen_width - 200, y=screen_height - 500, width=400, height=400)

        # Add clock
        self.clock_label = Label(self.root, text="00:00:00", font=('Arial', 30, 'bold'), fg='white', bg='#033054')
        self.clock_label.place(x=screen_width - 200, y=screen_height - 150)

        # Start the clock
        self.update_time()
        
        
        
        
        
        
        

    

        
        
        # Background Image
        self.back_img = Image.open("BG3.png")
        self.back_img = self.back_img.resize((int(screen_width * .25), 425), Image.LANCZOS)
        self.back_img = ImageTk.PhotoImage(self.back_img)
        self.l_back = Label(self.root, image=self.back_img)
        self.l_back.place(x=500, y=380, width=screen_width, height=425)
        
        
        # #variables
        self.var_dis=StringVar()
        self.var_tour=StringVar()
        self.var_hotel=StringVar()
        self.var_hotel_contact=StringVar()
        self.var_agency=StringVar()
        self.var_agency_contact=StringVar()
        
        
        
        
        #widget
        lbl_dis = Label(self.root, text='District Name :', font=('Algerian', 20, 'bold'), fg='white', bg='#033054',compound=RIGHT).place(x=60, y=380,width=270)
        lbl_tourist = Label(self.root, text='Tourist Spot :', font=('Algerian', 20, 'bold'), fg='white', bg='#033054',compound=RIGHT).place(x=60, y=420,width=270)
        lbl_hotels = Label(self.root, text='Hotel :', font=('Algerian', 20, 'bold'), fg='white', bg='#033054',compound=RIGHT).place(x=60, y=460,width=270)
        lbl_hotels_contact = Label(self.root, text='Hotel Contact:', font=('Algerian', 20, 'bold'), fg='white', bg='#033054',compound=RIGHT).place(x=60, y=500,width=270)
        lbl_agency = Label(self.root, text='Agency:', font=('Algerian', 20, 'bold'), fg='white', bg='#033054',compound=RIGHT).place(x=60, y=540,width=270)
        lbl_agency_contact = Label(self.root, text='Agency contact:', font=('Algerian', 20, 'bold'), fg='white', bg='#033054',compound=RIGHT).place(x=60, y=580,width=270)
        
        
        
        self.text_dis = Entry(self.root, textvariable=self.var_dis, font=('times new roman', 20, 'bold'), fg='white', bg='#b5daff')
        self.text_dis.place(x=350, y=380, width=300)

        self.text_tourist = Entry(self.root, textvariable=self.var_tour, font=('times new roman', 20, 'bold'), fg='white', bg='#b5daff')
        self.text_tourist.place(x=350, y=420, width=300)

        self.text_hotels = Entry(self.root, textvariable=self.var_hotel, font=('times new roman', 20, 'bold'), fg='white', bg='#b5daff')
        self.text_hotels.place(x=350, y=460, width=300)
        
        self.text_hotels_contact = Entry(self.root, textvariable=self.var_hotel_contact, font=('times new roman', 20, 'bold'), fg='white', bg='#b5daff')
        self.text_hotels_contact.place(x=350, y=500, width=300)
        
        self.text_agency = Entry(self.root, textvariable=self.var_agency, font=('times new roman', 20, 'bold'), fg='white', bg='#b5daff')
        self.text_agency.place(x=350, y=540, width=300)
        
        self.text_agency_contact = Entry(self.root, textvariable=self.var_agency_contact, font=('times new roman', 20, 'bold'), fg='white', bg='#b5daff')
        self.text_agency_contact.place(x=350, y=580, width=300)
        
        
        
        
        #butt
        self.sv_but = Button(self.root,text='Save', font=('times new roman', 20, 'bold'),cursor='hand2', fg='white', bg='#7351fc',command=self.add)
        self.sv_but.place(x=140, y=640, width=100)

        self.up_but = Button(self.root,text='Delete',  font=('times new roman', 20, 'bold'),cursor='hand2', fg='white', bg='#7351fc',command=self.delete)
        self.up_but.place(x=250, y=640, width=100)

        self.del_but = Button(self.root,text='Clear', font=('times new roman', 20, 'bold'),cursor='hand2', fg='white', bg='#7351fc',command=self.clre)
        self.del_but.place(x=360, y=640, width=100)
        
        
        
        
        
        
        
        
        
        
        
        #search bar
        self.var_dists=StringVar()
        
        lbl_notation = Label(self.root, text='Notation : Search by disrtict. In missing information enter "-" .', font=('times new roman', 12, 'bold'),fg='red').place(x=screen_width-855, y=370,width=550)
        
        lbl_dists = Label(self.root, text='  District Name : ', font=('Algerian', 18, 'bold'), fg='blue',compound=RIGHT).place(x=screen_width-800, y=400,width=220)
        self.text_dists = Entry(self.root, textvariable=self.var_dists, font=('times new roman', 20, 'bold'), fg='white', bg='#b5daff')
        self.text_dists.place(x=screen_width-550, y=400, width=300)
        
        self.sear_but = Button(self.root,text='Search', font=('times new roman', 18, 'bold'),cursor='hand2', fg='white', bg='#7351fc',command=self.search)
        self.sear_but.place(x=screen_width-200, y=390, width=100)

        # self.clr_but = Button(self.root,text='Clear', font=('times new roman', 20, 'bold'),cursor='hand2', fg='white', bg='#7351fc')
        # self.clr_but.place(x=510, y=450, width=100)
        
        
        
        #show
        fst_show=LabelFrame(self.root,bd=2,relief=RIDGE,bg='#55e014')
        fst_show.place(x=screen_width-820,y=450,width=800,height=200)
        
        
        scrlr=Scrollbar(fst_show,orient=HORIZONTAL)
        scrlb=Scrollbar(fst_show,orient=VERTICAL)
        
        self.showtbl=ttk.Treeview(fst_show,columns=("id","district","tourist_spot","hotels","hotelcnt","agency","agencycnt"),xscrollcommand=scrlr.set,yscrollcommand=scrlb.set)
        scrlr.pack(side=BOTTOM,fill=X)
        scrlb.pack(side=RIGHT,fill=Y)
        scrlr.config(command=self.showtbl.xview)
        scrlb.config(command=self.showtbl.yview)
        
        
        
        
        self.showtbl.heading("id",text="ID")
        self.showtbl.heading("district",text="District Name")
        self.showtbl.heading("tourist_spot",text="Tourist Spot Name")
        self.showtbl.heading("hotels",text="Nearby Hotel")
        self.showtbl.heading("hotelcnt",text="Hotel Contact")
        self.showtbl.heading("agency",text="Agency")
        self.showtbl.heading("agencycnt",text="Agency Contact")
        self.showtbl["show"]='headings'
        
        
        self.showtbl.column("id",width=50)
        self.showtbl.column("district",width=200)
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
        
        
        
    # def update(self):
    #         con=sqlite3.connect(database="explore_bangladesh.db")
    #         cur=con.cursor()
    #         try:
    #             if self.var_dis.get()=="":
    #                 messagebox.showerror('error','District input is null',parent=self.root)
    #             else:
    #                 cur.execute("INSERT INTO utsho(district,tourist_spot,hotels,hotelcnt,agency,agencycnt) VALUES(?,?,?,?,?,?)",(
    #                     self.var_dis.get(),
    #                     self.var_tour.get(),
    #                     self.var_hotel.get(),
    #                     self.var_hotel_contact.get(),
    #                     self.var_agency.get(),
    #                     self.var_agency_contact.get()
    #                 )) 
    #                 con.commit()
    #                 messagebox.showinfo('success',"Data save succesfully",parent=self.root)
    #                 self.view()
    #         except Exception as exe:
    #             messagebox.showerror('error',f"Error due to {str(exe)}") 
    
    
    def search(self):
            con=sqlite3.connect(database="explore_bangladesh.db")
            cur=con.cursor()
            try:
                cur.execute(f"select* from utsho  where district like '%{self.var_dists.get()}%'")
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
         
    def delete(self):
            con=sqlite3.connect(database="explore_bangladesh.db")
            cur=con.cursor()
        
            try:
                if self.var_dis.get()=="":
                    messagebox.showerror('error','District input is null',parent=self.root)
                else:
                    a=messagebox.askyesno('confirm','Do you want to delete ?',parent=self.root)
                    if a==True:
                        cur.execute("DELETE FROM UTSHO WHERE district=? AND hotels=? AND  tourist_spot=?",(
                        self.var_dis.get(),
                       
                        self.var_hotel.get(),
                         self.var_tour.get(),
                        
                    )) 
                        
                    con.commit()
                    self.clre()
                    self.view()
                    messagebox.showinfo('success',"Data deleted succesfully",parent=self.root)
                    
                    
                    
            except Exception as exe:
                messagebox.showerror('error',f"Error due to {str(exe)}")
                
                
    # def search(self):
    #         con=sqlite3.connect(database="explore_bangladesh.db")
    #         cur=con.cursor()
    #         try:
    #             if self.var_dis.get()=="":
    #                 messagebox.showerror('error','District input is null',parent=self.root)
    #             else:
    #                 cur.execute("SELECT * FROM utsho WHERE district LIKE '%{self.var_dists.get()}%'",(
    #                     self.var_dists.get()
                        
    #                 )) 
    #                 con.commit()
    #                 self.view()
    #                 messagebox.showinfo('success',"Data save succesfully",parent=self.root)
                    
    #         except Exception as exe:
    #             messagebox.showerror('error',f"Error due to {str(exe)}")
    
                              
    def add(self):
            con=sqlite3.connect(database="explore_bangladesh.db")
            cur=con.cursor()
            try:
                if self.var_dis.get()=="":
                    messagebox.showerror('error','District input is null',parent=self.root)
                else:
                    cur.execute("INSERT INTO utsho(district,tourist_spot,hotels,hotelcnt,agency,agencycnt) VALUES(?,?,?,?,?,?)",(
                        self.var_dis.get(),
                        self.var_tour.get(),
                        self.var_hotel.get(),
                        self.var_hotel_contact.get(),
                        self.var_agency.get(),
                        self.var_agency_contact.get()
                    )) 
                    con.commit()
                    self.view()
                    messagebox.showinfo('success',"Data save succesfully",parent=self.root)
                    
            except Exception as exe:
                messagebox.showerror('error',f"Error due to {str(exe)}")
                    
                    
                    
    def view(self):
            con=sqlite3.connect(database="explore_bangladesh.db")
            cur=con.cursor()
            try:
                cur.execute("select* from utsho  order by district")
                rows=cur.fetchall()
                self.showtbl.delete(*self.showtbl.get_children())
                for row in rows:
                    self.showtbl.insert('',END,values=row)
                    
                
                      
                    
            except Exception as exe:
                messagebox.showerror('error',f"Error due to {str(exe)}")
        
        
        
        
        
        
        
        
        
        
        
        
        

        # # Footer
        # footer = Label(self.root, text="EXPLORE BANGLADESH \n For any advice or technical issue contact: 01865884889 \n", font=("Courier New", 15,), bg="#00fff2", fg="black")
        # footer.pack(side=BOTTOM, fill=X)
#connecting button
    def add_home(self):
        from sdp1 import utsho
        new_win = Toplevel(self.root)
        utsho(new_win)    
        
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
    
    def add_about(self):
        from about import Autsho
        new_wint = Toplevel(self.root)
        Autsho(new_wint) 

    def exit_app(self):
        self.root.quit()
        self.root.destroy()
        
    


if __name__ == "__main__":
    root = Tk()
    app = LoginPage(root)
    root.mainloop()
