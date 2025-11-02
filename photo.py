from tkinter import *
from PIL import Image, ImageTk
import webbrowser  # For opening map links

class Putsho:
    def __init__(self, root):
        self.root = root
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        self.root.geometry(f"{screen_width}x{screen_height-50}+0+0")
        self.root.title('Explore Bangladesh')

        # Add Title and Logo
        img_logo = Image.open("logo.png").resize((60, 70), Image.LANCZOS)  # Set fixed width and height (50x50)
        self.img_logo = ImageTk.PhotoImage(img_logo)
        lbl_title = Label(self.root, text='  EXPLORE BANGLADESH', font=('Algerian', 40, 'bold'), compound='left', image=self.img_logo, fg='#ff3300', bg='#ccccff')
        lbl_title.place(x=0, y=0, width=screen_width, height=70)
        
        
        
        
        
        # #logo 
        # img_logo = Image.open("logo.png").resize((60, 70), Image.LANCZOS)  # Set fixed width and height (50x50)
        # self.img_logo = ImageTk.PhotoImage(img_logo)

        # # Label definition inside the class
        # lbl_title = Label(self.root, text='  EXPLORE BANGLADESH', font=('Algerian', 40, 'bold'), compound='left', image=self.img_logo, fg='#ff3300', bg='#ccccff')
        # lbl_title.place(x=0, y=0, width=screen_width, height=70)
        
        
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

        Admin_button = Button(fst_frame, text="Admin", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2").place(
            x=start_x + button_width + spacing, y=2, width=button_width, height=50)

        Tourist_Spot_button = Button(fst_frame, text="Tourist Places", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2").place(
            x=start_x + (button_width + spacing) * 2, y=2, width=button_width, height=50)

        Hotels_button = Button(fst_frame, text="Hotels", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2").place(
            x=start_x + (button_width + spacing) * 3, y=2, width=button_width, height=50)

        Photo_button = Button(fst_frame, text="Photo", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2").place(
            x=start_x + (button_width + spacing) * 4, y=2, width=button_width, height=50)
        
        District_button = Button(fst_frame, text="District", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2",command=self.add_district).place(
            x=start_x + (button_width + spacing) * 5, y=2, width=button_width, height=50)

        Logout_button = Button(fst_frame, text="Log Out", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2").place(
            x=start_x + (button_width + spacing) * 6, y=2, width=button_width, height=50)

        Exit_button = Button(fst_frame, text="Exit", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2",command= self.exit_app).place(
            x=start_x + (button_width + spacing) * 7, y=2, width=button_width, height=50)

        
        
        #background 
     
        
        # self.back_img=Image.open("BG11.jpg")
        # self.back_img = self.back_img.resize((int(screen_width*.25), 425), Image.LANCZOS)
        # self.back_img=ImageTk.PhotoImage(self.back_img)
        
        # self.l_back=Label(self.root,image=self.back_img).place(x=0,y=380,width=screen_width,height=425)
        
        self.back_img=Image.open("BG1.png")
        self.back_img = self.back_img.resize((int(screen_width*.25), 425), Image.LANCZOS)
        self.back_img=ImageTk.PhotoImage(self.back_img)
        
        self.l_back=Label(self.root,image=self.back_img).place(x=600,y=380,width=screen_width,height=425)
        
        
        
        
        
        
        
        
        
        
        

        # Add Search Entry and Button
        self.search_entry = Entry(self.root, font=("Arial", 14), fg='black', bg='#f0f0f0')
        self.search_entry.place(x=screen_width//5, y=340, width=screen_width//5, height=30)

        search_button = Button(self.root, text="Search Place", font=("Arial", 14, "bold"), bg="#02fafa", fg="#2802fa", cursor="hand2", command=self.search_place)
        search_button.place(x=screen_width//5, y=370, width=screen_width//5, height=30)

        # Frame to display place info
        self.place_frame = Frame(self.root, bg='#d9f2ff')
        self.place_frame.place(x=10, y=400, width=int(screen_width*.65), height=600)

        # Footer
        footer = Label(self.root, text="EXPLORE BANGLADESH \n For any advice or technical issue contact: 01865884889 \n",
                       font=("Courier New", 15), bg="#00fff2", fg="black")
        footer.pack(side=BOTTOM, fill=X)

    def open_map(self, url):
        """Opens a map link in the default web browser."""
        webbrowser.open(url)

    def search_place(self):
        """Search for a place and display corresponding information."""
        place_name = self.search_entry.get().strip().lower()

        # Clear previous content in the place frame
        for widget in self.place_frame.winfo_children():
            widget.destroy()

        if place_name == 'dhaka':
            self.display_place_info("Dhaka", "Dhaka is the capital city of Bangladesh.", "https://goo.gl/maps/J2B9QhFvRSt", "BG1.png")
        elif place_name == 'joypurhat':
            self.display_place_info("Joypurhat", "Joypurhat is a district located in the northwestern part of Bangladesh.", "https://goo.gl/maps/abcd1234", "joypurhat.png")
        else:
            no_result_label = Label(self.place_frame, text="No information available for this place.", font=("Arial", 16), fg="red", bg="#d9f2ff")
            no_result_label.pack(pady=20)

    def display_place_info(self, place_name, description, map_url, img_file):
        """Display information about a place."""
        # Description Label
        place_description = Label(self.place_frame, text=description, font=("Arial", 15), fg="black", bg="#d9f2ff")
        place_description.pack(pady=10)

        # Map Link
        map_link = Label(self.place_frame, text=f"Open Map of {place_name}", font=("Arial", 12, "underline"), fg="blue", bg="#d9f2ff", cursor="hand2")
        map_link.pack(pady=5)
        map_link.bind("<Button-1>", lambda e: self.open_map(map_url))

        # Place Image
        place_img = Image.open(img_file).resize((400, 400), Image.LANCZOS)
        self.place_photo = ImageTk.PhotoImage(place_img)
        place_label = Label(self.place_frame, image=self.place_photo, bg='#d9f2ff')
    
        place_label.pack(pady=10)
        
       #add button 
    def add_district(self):
        from district import Disutsho,DetailApp  # Import here to avoid circular dependency
        self.new_win = Toplevel(self.root)
        self.new_obj = Disutsho(self.new_win)
        
    def add_home(self):
        from sdp1 import utsho  # Import here to avoid circular dependency
        self.new_winh = Toplevel(self.root)
        self.new_objh = utsho(self.new_winh)
        
        
        
    #exit
    def exit_app(self):
        self.root.quit() 
        self.root.destroy()

if __name__ == "__main__":
    root = Tk()
    obj = Putsho(root)
    root.mainloop()
