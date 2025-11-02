from tkinter import *
from tkinter import messagebox
from tkinter import ttk
from PIL import Image, ImageTk
import webbrowser
from sdp1 import utsho


class Putsho:
    def __init__(self, root):
        self.root = root
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        self.root.geometry(f"{screen_width}x{screen_height-50}+0+0")
        self.root.title("Explore Bangladesh")
        self.root.focus_force()

        # Title section
        img_logo = Image.open("logo.png").resize((60, 70), Image.LANCZOS)
        self.img_logo = ImageTk.PhotoImage(img_logo)
        lbl_title = Label(
            self.root,
            text="  EXPLORE BANGLADESH",
            font=("Algerian", 40, "bold"),
            compound="left",
            image=self.img_logo,
            fg="#ff3300",
            bg="#ccccff",
        )
        lbl_title.place(x=0, y=0, width=screen_width, height=70)
        
        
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

        Admin_button = Button(fst_frame, text="Admin", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2",command=self.add_admin).place(
            x=start_x + button_width + spacing, y=2, width=button_width, height=50)

        Tourist_Spot_button = Button(fst_frame, text="Tourist Places", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2",command=self.add_tplace).place(
            x=start_x + (button_width + spacing) * 2, y=2, width=button_width, height=50)

        Hotels_button = Button(fst_frame, text="Hotels", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2",command=self.add_hotel).place(
            x=start_x + (button_width + spacing) * 3, y=2, width=button_width, height=50)

        Photo_button = Button(fst_frame, text="Photo", font=("Courier New", 15, "bold"), bg="#1e85eb", fg="white", cursor="hand2").place(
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
        # self.l_back=Label(self.root,image=self.back_img).place(x=0,y=380,width=screen_width,height=425)
        
        self.back_img=Image.open("BG1.png")
        self.back_img = self.back_img.resize((int(screen_width*.25), 425), Image.LANCZOS)
        self.back_img=ImageTk.PhotoImage(self.back_img)
        
        self.l_back=Label(self.root,image=self.back_img).place(x=600,y=380,width=screen_width,height=425)
        
        
        

        # Main frame with scrollbar (Scrollable Frame)
        show_frame_width = int(screen_width * 0.75)
        show_frame_height = screen_height - 450

        main_frame = Frame(self.root, bd=2, relief=RIDGE, bg="#000000")
        main_frame.place(x=10, y=350, width=show_frame_width, height=show_frame_height)

        # Scrollbar and Canvas Setup
        canvas = Canvas(main_frame, bg="#000000", highlightthickness=0)
        scrollbar = Scrollbar(main_frame, orient=VERTICAL, command=canvas.yview)
        scrollable_frame = Frame(canvas, bg="#000000")

        # Adjust canvas width to match show_frame
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw", width=show_frame_width - 20)

        # Bind the scrollbar to the canvas
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        canvas.configure(yscrollcommand=scrollbar.set)

        # Pack the canvas and scrollbar
        canvas.pack(side=LEFT, fill=BOTH, expand=True)
        scrollbar.pack(side=RIGHT, fill=Y)

        # Embedding the DetailApp functionality
        DetailApp(scrollable_frame)  # Pass `scrollable_frame` as the parent for DetailApp

        # Footer
        footer = Label(
            self.root,
            text="EXPLORE BANGLADESH \nFor any advice or technical issues contact: 01865884889\n",
            font=("Courier New", 15),
            bg="#00fff2",
            fg="black",
        ).pack(side=BOTTOM, fill=X)
        self.root.focus_force()
    # home add
    def add_home(self):
        from sdp1 import utsho  # Import here to avoid circular dependency
        self.new_winh = Toplevel(self.root)
        self.new_objh = utsho(self.new_winh)
        
    def add_admin(self):
        from ad import LoginPage  # Import the LoginPage class here to avoid circular dependency
        self.new_wina = Toplevel(self.root)
        self.new_obja = LoginPage(self.new_wina)


        
    def add_hotel(self):
        from hotel import Hutsho
        new_win = Toplevel(self.root)
        Hutsho(new_win)    
    
    
    def add_about(self):
        from about import Autsho
        new_wint = Toplevel(self.root)
        Autsho(new_wint)
        
        
    def add_tplace(self):
        from tplace import Tutsho
        new_wint = Toplevel(self.root)
        Tutsho(new_wint)    
        
    def add_district(self):
        from district import Disutsho,DetailApp  # Import here to avoid circular dependency
        self.new_win = Toplevel(self.root)
        self.new_obj = Disutsho(self.new_win)   
        
        
        
        
        
    #exit
    def exit_app(self):
        self.root.quit() 
        self.root.destroy()
        
        


class DetailApp:
    def __init__(self, root):
        self.root = root

        # Label for instructions
        self.label = Label(root, text="Enter an item (e.g., Joypurhat, Dhaka):", font=("Arial", 14), bg="#000000", fg="white")
        self.label.pack(pady=10)

        # Entry box
        self.entry = Entry(root, font=("Arial", 14), width=30)
        self.entry.pack(pady=10)

        # Submit button
        self.submit_button = Button(root, text="Submit", font=("Arial", 14), command=self.display_details)
        self.submit_button.pack(pady=10)

        # Frame for output
        self.output_frame = Frame(root, bg="#000000")
        self.output_frame.pack(pady=20)

        # Details for items (map link, image, and text file paths for description)
        self.details = {

             "patenga sea beach": {
                "name": "patenga sea beach",
                "image": "patenga sea beach.jpg",
                "map_link": "https://maps.app.goo.gl/U5abf2azpJCpbSLS6",
                "description_file": "patenga.text",
            },
             "ahasan manzil": {
                "name": "ahasan manzil",
                "image": "ahasan manzil.jpg",
                "map_link": "https://maps.app.goo.gl/vv4UB4UXbmFMWR288",
                "description_file": "patenga.text",
            },
            "t-bath": {
                "name": "t-bath",
                "image": "t-bath.jpg",
                "map_link": "https://maps.app.goo.gl/23QzvbeA24rPLVwB6",
                "description_file": "patenga.text",
            },
            "cox's bazar": {
                "name": "cox's bazar",
                "image": "cox's bazar.jpg",
                "map_link": "https://maps.app.goo.gl/ZNvA8KVkDV33koGy9",
                "description_file": "patenga.text",
            },
            "Lalbagh Fort": {
                "name": "Lalbagh Fort",
                "image": "Lalbagh Fort.jpg",
                "map_link": "https://maps.app.goo.gl/BmgWCWKqsfPufgfk8",
                "description_file": "patenga.text",
            },
            "ramana park": {
                "name": "ramana park",
                "image": "ramana park.jpg",
                "map_link": "https://maps.app.goo.gl/XkNte7rbNnbGMnpq9",
                "description_file": "patenga.text",
            },
            "sixty dome mosque": {
                "name": "sixty dome mosque",
                "image": "sixty dome mosque.jpg",
                "map_link": "https://maps.app.goo.gl/a79URzdaFYm2KHPZ7",
                "description_file": "patenga.text",
            },
            "boga lake": {
                "name": "boga lake",
                "image": "bogalake.jpg",
                "map_link": "https://maps.app.goo.gl/4mEbMPWBCpFgQQf87",
                "description_file": "patenga.text",
            },
             "floating guava market": {
                "name": "floating guava market",
                "image": "floating guava market.jpg",
                "map_link": "https://maps.app.goo.gl/vzcEYaVjDXmjSAoW9",
                "description_file": "patenga.text",
            },
              "pream jamunar ghat": {
                "name": "pream jamunar ghat",
                "image": "pream jamunar ghat.jpg",
                "map_link": "https://maps.app.goo.gl/XxYSBtmLxdnW16NRA",
                "description_file": "patenga.text",
            },
             "Dua Lake": {
                "name": "Dua Lake",
                "image": "Dua Lake.jpg",
                "map_link": "https://maps.app.goo.gl/4HRRhsrbQRa7oi7k7",
                "description_file": "patenga.text",
            },
            
            
        }

    def load_description(self, file_path):
        try:
            with open(file_path, "r") as file:
                return file.read()
        except FileNotFoundError:
            messagebox.showerror("Error", f"Description file '{file_path}' not found.")
            return None

    def display_details(self):
        for widget in self.output_frame.winfo_children():
            widget.destroy()

        item = self.entry.get().strip().lower()

        if item in self.details:
            detail = self.details[item]

            

            # Map link
            if "map_link" in detail:
                map_link = detail["map_link"]
                map_label = Label(
                    self.output_frame,
                    text=f"View {detail['name']} on Map",
                    font=("Arial", 14, "underline"),
                    fg="blue",
                    bg="#000000",
                    cursor="hand2",
                )
                map_label.pack(pady=5)
                map_label.bind("<Button-1>", lambda e: self.open_map(map_link))

            # Image
            try:
                img = Image.open(detail["image"]).resize((600, 500), Image.LANCZOS)
                img = ImageTk.PhotoImage(img)
                img_label = Label(self.output_frame, image=img, bg="#000000")
                img_label.image = img
                img_label.pack(pady=10)
            except FileNotFoundError:
                messagebox.showerror("Error", f"Image file '{detail['image']}' not found.")

            # Description
            
        else:
            messagebox.showerror("Error", f"No details found for '{item}'.")

    def open_map(self, url):
        try:
            webbrowser.open_new_tab(url)
        except Exception as e:
            messagebox.showerror("Error", f"Could not open map: {e}")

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
        
     
                  
    def add_district(self):
        from district import Disutsho,DetailApp  # Import here to avoid circular dependency
        self.new_win = Toplevel(self.root)
        self.new_obj = Disutsho(self.new_win)
    
    def add_about(self):
        from about import Autsho
        new_wint = Toplevel(self.root)
        Autsho(new_wint)

# Run the application

if __name__ == "__main__":
   
        
    root = Tk()
    obj = Putsho(root)
    root.mainloop()
