from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector    

class Student:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        # ===========Variables==============
        self.var_dep=StringVar()
        self.var_course=StringVar()
        self.var_year=StringVar()
        self.var_sem=StringVar()
        self.var_id=StringVar()
        self.var_name=StringVar()
        self.var_div=StringVar()
        self.var_roll=StringVar()
        self.var_gender=StringVar()
        self.var_dob=StringVar()    
        self.var_email=StringVar()
        self.var_phone=StringVar()
        self.var_address=StringVar()
        self.var_teacher=StringVar()
        self.var_photo=StringVar()



        # First Image
        img=Image.open(r"C:\Users\Manis\Desktop\face_recognition system\college_image\face-recognition.png")
        img=img.resize((500, 130))
        self.photoimg = ImageTk.PhotoImage(img)

        # Displays the first image 
        f_lbl = Label(self.root, image=self.photoimg)
        f_lbl.place(x=0, y=0, width=500, height=130)
         
        # Second Image
        img1=Image.open(r"C:\Users\Manis\Desktop\face_recognition system\college_image\smart-attendance.jpg")
        img1=img1.resize((500, 130))
        self.photoimg1 = ImageTk.PhotoImage(img1)

        f_lbl = Label(self.root, image=self.photoimg1)
        f_lbl.place(x=500, y=0, width=500, height=130)

        # Third Image
        img2=Image.open(r"C:\Users\Manis\Desktop\face_recognition system\college_image\iStock-182059956_18390_t12.jpg")
        img2=img2.resize((550, 130))      
        self.photoimg2 = ImageTk.PhotoImage(img2)

        f_lbl=Label(self.root, image=self.photoimg2)
        f_lbl.place(x=1000, y=0, width=550, height=130)

        #Backgrond image
        img3=Image.open(r"C:\Users\Manis\Desktop\face_recognition system\college_image\backgroundimage.jpg")
        img3=img3.resize((1530, 710))
        self.photoimg3 = ImageTk.PhotoImage(img3)

        bg_img=Label(self.root, image=self.photoimg3)
        bg_img.place(x=0, y=130, width=1530, height=710)

        title_lbl=Label(bg_img,text="FACE RECOGNITION ATTENDANCE MANAGEMENT SYSTEM ",font=("time new roman",35,"bold"),bg="white",fg="green")
        title_lbl.place(x=0,y=0,width=1530,height=45)

        main_frame=Frame(bg_img,bd=2,bg="white")
        main_frame.place(x=20,y=50,width=1480,height=600)

        #Left Side label frame
        l_frame=LabelFrame(main_frame,bd=2,bg="white",relief=RIDGE,text="Student Details",font=(" times new roman ",12,"bold"))
        l_frame.place(x=10,y=10,width=730,height=580)

        img_l=Image.open(r"C:\Users\Manis\Desktop\face_recognition system\college_image\AdobeStock_303989091.jpeg")
        img_l=img_l.resize((720, 130))      
        self.photoimg_l = ImageTk.PhotoImage(img_l)

        f_lbl=Label(l_frame, image=self.photoimg_l)
        f_lbl.place(x=5, y=0, width=720, height=130)
        

        #current course
        current_course_frame=LabelFrame(l_frame,bd=2,bg="white",relief=RIDGE,text="Current Course Information",font=("times new roman",12,"bold"))
        current_course_frame.place(x=5,y=135,width=720,height=115)

        #Department
        dep_label=Label(current_course_frame,text="Department",font=("times new roman",13,"bold"),bg="white")
        dep_label.grid(row=0,column=0,padx=10,sticky=W)

        dep_combo=ttk.Combobox(current_course_frame,textvariable=self.var_dep,font=("times new roman",13,"bold"),state="readonly",width=20)
        dep_combo["values"]=("Select Department","Computer Science","Civil","Mechanical","Electronics","Electrical","Food Technology","Biotechnology","Chemical","AI&DS","AI&ML","Data Science","Cyber Security","Business Analytics","Robotics","Cloud Computing")
        dep_combo.current(0)
        dep_combo.grid(row=0,column=1,padx=2,pady=10,sticky=W)

        #Course
        course_label=Label(current_course_frame,text="Course",font=("times new roman",13,"bold"),bg="white")
        course_label.grid(row=0,column=2,padx=10,sticky=W)

        course_combo=ttk.Combobox(current_course_frame,textvariable=self.var_course,font=("times new roman",13,"bold"),state="readonly",width=20)
        course_combo["values"]=("Select Course","Diploma","B.Tech","M.Tech","PhD","MBA","BBA","BCA")
        course_combo.current(0)
        course_combo.grid(row=0,column=3,padx=2,pady=10,sticky=W)

        #Year
        year_label=Label(current_course_frame,text="Year",font=("times new roman",13,"bold"),bg="white")
        year_label.grid(row=1,column=0,padx=10,sticky=W)

        year_combo=ttk.Combobox(current_course_frame,textvariable=self.var_year,font=("times new roman",13,"bold"),state="readonly",width=20)
        year_combo["values"]=("Select Year","2020-24","2021-25","2022-24","2023-26","2024-27","2025-27","2026-28","2027-29","2022-26","2023-27","2024-28","2025-29")
        year_combo.current(0)
        year_combo.grid(row=1,column=1,padx=2,pady=10,sticky=W)

        #Semester
        semester_label=Label(current_course_frame,text="Semester",font=("times new roman",13,"bold"),bg="white")
        semester_label.grid(row=1,column=2,padx=10,sticky=W)

        semester_combo=ttk.Combobox(current_course_frame,textvariable=self.var_sem,font=("times new roman",13,"bold"),state="readonly",width=20)
        semester_combo["values"]=("Select Semester","Semester-1","Semester-2","Semester-3","Semester-4","Semester-5","Semester-6","Semester-7","Semester-8")
        semester_combo.current(0)
        semester_combo.grid(row=1,column=3,padx=2,pady=10,sticky=W)

        #Class Student information
        c_frame=LabelFrame(l_frame,bd=2,bg="white",relief=RIDGE,text="Class Student Information",font=("times new roman",12,"bold"))
        c_frame.place(x=5,y=250,width=720,height=300)

        #Student ID
        sid_label=Label(c_frame,text="StudentID:",font=("times new roman",13,"bold"),bg="white")
        sid_label.grid(row=0,column=0,padx=10,pady=5,sticky=W)

        sid_entry=ttk.Entry(c_frame,textvariable=self.var_id,width=20,font=("times new roman",13,"bold"))
        sid_entry.grid(row=0,column=1,padx=10,pady=5,sticky=W)

        #Student name
        s_label=Label(c_frame,text="Student Name:",font=("times new roman",13,"bold"),bg="white")
        s_label.grid(row=0,column=2,padx=10,pady=5,sticky=W)

        s_entry=ttk.Entry(c_frame,textvariable=self.var_name,width=20,font=("times new roman",13,"bold"))
        s_entry.grid(row=0,column=3,padx=10,pady=5,sticky=W)

        #Class division
        class_div_label=Label(c_frame,text="Division:",font=("times new roman",13,"bold"),bg="white")
        class_div_label.grid(row=1,column=0,padx=10,pady=5,sticky=W)

        class_div_entry=ttk.Entry(c_frame,textvariable=self.var_div,width=20,font=("times new roman",13,"bold"))
        class_div_entry.grid(row=1,column=1,padx=10,pady=5,sticky=W)

        #Roll No
        roll_no_label=Label(c_frame,text="Roll No:",font=("times new roman",13,"bold"),bg="white")
        roll_no_label.grid(row=1,column=2,padx=10,pady=5,sticky=W)

        roll_no_entry=ttk.Entry(c_frame,textvariable=self.var_roll,width=20,font=("times new roman",13,"bold"))
        roll_no_entry.grid(row=1,column=3,padx=10,pady=5,sticky=W)

        #Gender
        gender_label=Label(c_frame,text="Gender:",font=("times new roman",13,"bold"),bg="white")
        gender_label.grid(row=2,column=0,padx=10,pady=5,sticky=W)

        gender_entry=ttk.Entry(c_frame,textvariable=self.var_gender,width=20,font=("times new roman",13,"bold"))
        gender_entry.grid(row=2,column=1,padx=10,pady=5,sticky=W)

        #DOB
        dob_label=Label(c_frame,text="DOB:",font=("times new roman",13,"bold"),bg="white")
        dob_label.grid(row=2,column=2,padx=10,pady=5,sticky=W)

        dob_entry=ttk.Entry(c_frame,textvariable=self.var_dob,width=20,font=("times new roman",13,"bold"))
        dob_entry.grid(row=2,column=3,padx=10,pady=5,sticky=W)

        #Email
        email_label=Label(c_frame,text="Email:",font=("times new roman",13,"bold"),bg="white")
        email_label.grid(row=3,column=0,padx=10,pady=5,sticky=W)

        email_entry=ttk.Entry(c_frame,textvariable=self.var_email,width=20,font=("times new roman",13,"bold"))
        email_entry.grid(row=3,column=1,padx=10,pady=5,sticky=W)

        #Phone No
        phone_label=Label(c_frame,text="Phone No:",font=("times new roman",13,"bold"),bg="white")
        phone_label.grid(row=3,column=2,padx=10,pady=5,sticky=W)

        phone_entry=ttk.Entry(c_frame,textvariable=self.var_phone,width=20,font=("times new roman",13,"bold"))
        phone_entry.grid(row=3,column=3,padx=10,pady=5,sticky=W)

        #Address
        address_label=Label(c_frame,text="Address:",font=("times new roman",13,"bold"),bg="white")
        address_label.grid(row=4,column=0,padx=10,pady=5,sticky=W)

        address_entry=ttk.Entry(c_frame,textvariable=self.var_address,width=20,font=("times new roman",13,"bold"))
        address_entry.grid(row=4,column=1,padx=10,pady=5,sticky=W)

        #Teacher Name
        teachr_label=Label(c_frame,text="Teacher's Name:",font=("times new roman",13,"bold"),bg="white")
        teachr_label.grid(row=4,column=2,padx=10,pady=5,sticky=W)

        teacher_entry=ttk.Entry(c_frame,textvariable=self.var_teacher,width=20,font=("times new roman",13,"bold"))
        teacher_entry.grid(row=4,column=3,padx=10,pady=5,sticky=W)

        #Radio Buttons
        self.var_radio1=StringVar()
        radionbtn1=ttk.Radiobutton(c_frame,variable=self.var_radio1,text="Take Photo Sample",value="Yes")
        radionbtn1.grid(row=6,column=0)
        
        radionbtn2=ttk.Radiobutton(c_frame,variable=self.var_radio1,text="No Photo Sample",value="No")
        radionbtn2.grid(row=6,column=1)

        #Buttons Frame
        b_frame=Frame(c_frame,bd=2,relief=RIDGE,bg="white")
        b_frame.place(x=0,y=200,width=715,height=35)

        #Save Button
        sv_btn=Button(b_frame,text="Save",command=self.add_data,width=17,font=("times new roman ",13,"bold"),bg="blue",fg="white")
        sv_btn.grid(row=0,column=0)

        #Update Button
        u_btn=Button(b_frame,text="Update",width=17,font=("times new roman ",13,"bold"),bg="blue",fg="white")
        u_btn.grid(row=0,column=1)

        #Delete Button
        d_btn=Button(b_frame,text="Delete",width=17,font=("times new roman ",13,"bold"),bg="blue",fg="white")
        d_btn.grid(row=0,column=2)

        #Reset Button
        r_btn=Button(b_frame,text="Reset",width=17,font=("times new roman ",13,"bold"),bg="blue",fg="white")
        r_btn.grid(row=0,column=3)
        
        #Photo Sample Buttons Frame
        b_frame1=Frame(c_frame,bd=2,relief=RIDGE,bg="white")
        b_frame1.place(x=0,y=235,width=715,height=35)

        #Take Photo Sample Button
        p_btn=Button(b_frame1,text="Take Photo Sample",width=35,font=("times new roman ",13,"bold"),bg="blue",fg="white")
        p_btn.grid(row=0,column=0)

        #Update Photo Sample Button
        u_btn=Button(b_frame1,text="Update Photo Sample",width=35,font=("times new roman ",13,"bold"),bg="blue",fg="white")
        u_btn.grid(row=0,column=1)


        #Right Side label frame
        r_frame=LabelFrame(main_frame,bd=2,bg="white",relief=RIDGE,text="Student Details",font=("times new roman",14,"bold"))
        r_frame.place(x=750,y=10,width=720,height=580)

        img_r=Image.open(r"C:\Users\Manis\Desktop\face_recognition system\college_image\explanation.jpg")
        img_r=img_r.resize((720, 130))      
        self.photoimg_r = ImageTk.PhotoImage(img_r)

        f_lbl=Label(r_frame, image=self.photoimg_r)
        f_lbl.place(x=5, y=0, width=720, height=130)
        

        
        #===========Search System==========
        s_frame=LabelFrame(r_frame,bd=2,bg="white",relief=RIDGE,text="Search System",font=("times new roman",12,"bold"))
        s_frame.place(x=5,y=135,width=710,height=70)

        #Search Label(Search By:)
        search_label=Label(s_frame,text="Search By:",font=("times new roman",15,"bold"),bg="red",fg="white")
        search_label.grid(row=0,column=0,padx=10,pady=5,sticky=W)

        search_combo=ttk.Combobox(s_frame,font=("times new roman",13,"bold"),state="readonly",width=15)
        search_combo["values"]=("Select","Roll_No","Phone_No","ID_No","Registration_No")
        search_combo.current(0)
        search_combo.grid(row=0,column=1,padx=2,pady=10,sticky=W)

        search_entry=ttk.Entry(s_frame,width=15,font=("times new roman",13,"bold"))
        search_entry.grid(row=0,column=2,padx=10,pady=5,sticky=W)

        #Search Button
        search_btn=Button(s_frame,text="Search",width=14,font=("times new roman",12,"bold"),bg="blue",fg="white")
        search_btn.grid(row=0,column=3,padx=4)

        #Show All Button
        s_btn=Button(s_frame,text="Show All",width=15,font=("times new roman",12,"bold"),bg="blue",fg="white")
        s_btn.grid(row=0,column=4,padx=4)

        #==========Table Frame===============
        t_frame=Frame(r_frame,bd=2,bg="white",relief=RIDGE)
        t_frame.place(x=5,y=210,width=710,height=250)

        #Scrollbar widgets(Horizontal and Vertical)
        scroll_x=ttk.Scrollbar(t_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(t_frame,orient=VERTICAL)

        self.student_table=ttk.Treeview(t_frame,column=("Name","Roll_No","Id","Sem","Dep","Course","Year","Div","DOB","Gender","Email","Phone","Address","Tearcher","Photo"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)
        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)
 
        #=========Studnt Table headings==========
        self.student_table.heading("Name",text="Name")
        self.student_table.heading("Roll_No",text="Roll No")
        self.student_table.heading("Id",text="Student ID")
        self.student_table.heading("Sem",text="Semester")
        self.student_table.heading("Dep",text="Department")
        self.student_table.heading("Course",text="Course")
        self.student_table.heading("Year",text="Year")     
        self.student_table.heading("Div",text="Division")
        self.student_table.heading("DOB",text="DOB")            
        self.student_table.heading("Gender",text="Gender")
        self.student_table.heading("Email",text="Email")    
        self.student_table.heading("Phone",text="Phone No")
        self.student_table.heading("Address",text="Address")
        self.student_table.heading("Tearcher",text="Teacher's Name")
        self.student_table.heading("Photo",text="PhotoSampleStatus")
        self.student_table["show"]="headings"

        #=========Student Table column==========
        self.student_table.column("Name",width=100)
        self.student_table.column("Roll_No",width=100)
        self.student_table.column("Id",width=100)
        self.student_table.column("Sem",width=100)
        self.student_table.column("Dep",width=100)
        self.student_table.column("Course",width=100)
        self.student_table.column("Year",width=100)
        self.student_table.column("Div",width=100)
        self.student_table.column("DOB",width=100)
        self.student_table.column("Gender",width=100)
        self.student_table.column("Email",width=100)
        self.student_table.column("Phone",width=100)
        self.student_table.column("Address",width=100)
        self.student_table.column("Tearcher",width=100)
        self.student_table.column("Photo",width=150)
    
        self.student_table.pack(fill=BOTH,expand=1)
        self.fetch_data()

    # ===============function declaration===========
    
    def add_data(self):
        if self.var_dep.get()=="Select Department" or self.var_name.get()=="" or self.var_id.get()=="":
            messagebox.showerror("Error","All Fields are required",parent=self.root)
        else:
            try:            
                conn=mysql.connector.connect(host="localhost",username="root",password="mk0203@#",database="face_recognitionsystem")
                my_cursor=conn.cursor()
                my_cursor.execute("insert into student values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",(
                                                                                                            self.var_dep.get(),
                                                                                                            self.var_course.get(),
                                                                                                            self.var_year.get(),
                                                                                                            self.var_sem.get(),
                                                                                                            self.var_id.get(),
                                                                                                            self.var_name.get(),
                                                                                                            self.var_div.get(),
                                                                                                            self.var_roll.get(),
                                                                                                            self.var_gender.get(),                                                                                                     
                                                                                                            self.var_dob.get(),
                                                                                                            self.var_email.get(), 
                                                                                                            self.var_phone.get(),   
                                                                                                            self.var_address.get(),
                                                                                                            self.var_teacher.get(),
                                                                                                            self.var_radio1.get()
                                                                                                            
                                                                                                            ))
                                                                                                            
                                                                                                            
                                                                                                                                                 
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success","Student details has been added Successfully",parent=self.root)
            except Exception as es:
                messagebox.showerror("Error",f"Due To:{str(es)}",parent=self.root)
            
#=================fetch data=================
    def fetch_data(self):
        conn=mysql.connector.connect(host="localhost",username="root",password="mk0203@#",database="face_recognitionsystem")
        my_cursor=conn.cursor()
        my_cursor.execute("select * from student")
        data=my_cursor.fetchall()

        if len(data)!=0:
            self.student_table.delete(*self.student_table.get_children())
            for i in data:
                self.student_table.insert("",END,values=i)
        conn.commit()
        conn.close()               

if __name__=="__main__":
    root=Tk()
    obj=Student(root)
    root.mainloop()
    