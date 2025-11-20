# importing tkinter
import tkinter as tk
from PIL.ImageTk import PhotoImage
from tkinter import messagebox
from tkinter import ttk
from tkinter import *
from tkinter import PhotoImage
from tkinter.font import Font
from PIL import Image, ImageTk
import random
import csv
from time import strftime
from tkcalendar import *
def tab0():  #login page line 14 to 1151
    def totab0():  #to login page line 15 to26
        #destroy home page and to login page
        btnn10.destroy()
        btnn40.destroy()
        btnn20.destroy()
        btnn30.destroy()
        btnn40.destroy()
        btnn50.destroy()
        labb10.destroy()
        labb20.destroy()
        label_pic.config(image=image_0) #update image for login page
        u_p1() #to login page in line 883
    def tab1(): #home page line 27 to 1072
        def totab3():  #destroy avail train page and go to home page line 28 to 36
            btn3.destroy()
            btn2.destroy()
            btn1.destroy()
            stationf.destroy()
            stationt.destroy()
            nam1.destroy()
            nam2.destroy()
            tab1() #to home page in line 27
        def totab4():#destroy book history page and go to home page  line 37 to 51
            can.delete(cann1)
            try:
                but2.destroy()
                can.destroy()
                but.destroy()
                ent.destroy()
                buto.destroy()
                tab1()  # in line 27
            except NameError:
                can.destroy()
                but.destroy()
                ent.destroy()
                buto.destroy()
                tab1()  #in line 27
        def totab1():#destroy booking page and go to home page line 52 to 76
            btnnn1.destroy()
            btnnn2.destroy()
            btnnn3.destroy()
            det1.destroy()
            det2.destroy()
            det3.destroy()
            det4.destroy()
            det5.destroy()
            det6.destroy()
            det8.destroy()
            det9.destroy()
            det10.destroy()
            en1.destroy()
            en2.destroy()
            en3.destroy()
            en4.destroy()
            en5.destroy()
            en6.destroy()
            en8.destroy()
            en9.destroy()
            en10.destroy()
            label_pic.config(image=image_1) #update image for home page
            u_p()  # buttons in home page in line 992
        def availtrain(): #page to available train line 76 to 322
            global btn1
            global btn2
            global btn3
            global stationf
            global stationt
            global nam1
            global nam2
            label_pic.config(image=image_3) #update image for availtrain page
            #destroy button and label in home page and goto availtrain page
            btnn10.destroy()
            btnn40.destroy()
            btnn20.destroy()
            btnn30.destroy()
            btnn40.destroy()
            btnn50.destroy()
            labb10.destroy()
            labb20.destroy()
            myfont = Font(family='Algerian', size=24, weight='bold')   #font
            nam1 = tk.Label(p, text='FROM :', font=myfont, bg='yellow', fg='red')  #from in availtrain
            nam1.place(x=10, y=240)
            nam2 = tk.Label(p, text="TO      :", font=myfont, bg='yellow', fg='red') #to in availtrain
            nam2.place(x=10, y=300)
            n = tk.StringVar()
            stationf = ttk.Combobox(p, font=myfont, height=40, width=20, textvariable=n)   #from satation
            stat1 = ['coimbatore', 'tirupur', 'erode', 'salem', 'jolarpettai', 'katpadi', 'arakkonam', 'chennai'] #station 1 list
            Listd1 = [0, 50, 50, 60, 120, 85, 61, 68]   #station 1 km
            stat2 = ['chennaiegmore', 'tambaram', 'chengalpattu', 'melmaruvathur', 'villupuram', 'virudhachalam', 'tiruchirappalli',
                     'dindigul', 'madurai', 'virudhunagar', 'tirunelveli', 'nagercoil', 'kanniyakumari']          #station 2 list
            Listd2 = [0, 24, 31, 36, 67, 55, 123, 94, 63, 43, 114, 73, 16]        #station 2 km
            stat3 = ['chennaiegmore', 'tambaram', 'chengalpattu', 'melmaruvathur', 'villupuram', 'mayiladuturai',
                     'kumbakonam','thanjavur', 'tiruchirappalli', 'dindigul', 'madurai', 'virudhunagar', 'tirunelveli', 'nagercoil',
                     'kanniyakumari']                   #stattion 3 list
            Listd3 = [0,24,31,36,67,123,31,39,50,94,63,43,114,73,16]    #station 3 km
            stationf['value'] = ('coimbatore', 'tirupur', 'erode', 'salem', 'jolarpettai', 'katpadi', 'arakkonam', 'chennai','chennaiegmore',
            'tambaram', 'chengalpattu', 'melmaruvathur', 'villupuram','mayiladuturai','kumbakaonam','thanjavur', 'virudhachalam', 'tiruchirappalli', 'dindigul',
            'madurai', 'virudhunagar', 'tirunelveli', 'nagercoil', 'kanniyakumari')    #station list for combobox 1
            stationf.place(x=160, y=240)
            stationf.current()
            n = tk.StringVar()
            stationt = ttk.Combobox(p, font=myfont, height=40, width=20, textvariable=n)
            stationt['value'] = (
            'coimbatore', 'tirupur', 'erode', 'salem', 'jolarpettai', 'katpadi', 'arakkonam', 'chennai',
            'chennaiegmore','tambaram', 'chengalpattu', 'melmaruvathur', 'villupuram', 'mayiladuturai', 'kumbakaonam', 'thanjavur', 'virudhachalam', 'tiruchirappalli', 'dindigul',
            'madurai', 'virudhunagar', 'tirunelveli', 'nagercoil', 'kanniyakumari')  #station list for combox 2
            stationt.place(x=160, y=300)
            stationt.current()
            def fan():  #to calculate fare for availtrain page line 123 to 213
                global d2
                global Rs
                a = stationf.get()
                b = stationt.get()
                if a in stat1 and b in stat1:
                    ind1 = stat1.index(a)
                    ind2 = stat1.index(b)
                    d = 0
                    for i in range(ind2 + 1):
                        d += Listd1[i]
                    d1 = 0
                    for j in range(ind1 + 1):
                        d1 += Listd1[j]
                    if ind1<ind2:
                        d2 = d - d1
                        far1 = d2 // 50
                        far = (far1 - 1) * 10
                        Rs = (far1 * 30) - far
                        dis1 = "Km =", d2, "Rupee=", Rs
                        mess = messagebox.showinfo("APK", message=dis1)
                    elif ind1==ind2:
                        d2=0
                        Rs=0
                        dis1 = "Km =", d2, "Rupee=", Rs
                        mess = messagebox.showinfo("APK", message=dis1)
                    else:
                        d2=-(d-d1)
                        far1 = d2 // 50
                        far = (far1 - 1) * 10
                        Rs = (far1 * 30) - far
                        dis1 = "Km =", d2, "Rupee=", Rs
                        mess = messagebox.showinfo("APK", message=dis1)
                elif a in stat2 and b in stat2:
                    ind1 = stat2.index(a)
                    ind2 = stat2.index(b)
                    d = 0
                    for i in range(ind2 + 1):
                        d += Listd2[i]
                    d1 = 0
                    for j in range(ind1 + 1):
                        d1 += Listd2[j]
                    if ind1<ind2:
                        d2 = d - d1
                        far1 = d2 // 50
                        far = ((far1) - 1) * 10
                        Rs = (far1 * 30) - far
                        dis10 = "Km =", d2, "Rupee=", Rs
                        mess = messagebox.showinfo("APK", message=dis10)
                    elif ind1>ind2:
                        d2=-(d-d1)
                        far1 = d2 // 50
                        far = ((far1) - 1) * 10
                        Rs = (far1 * 30) - far
                        dis11 = "Km =", d2, "Rupee=", Rs
                        mess = messagebox.showinfo("APK", message=dis11)
                    elif ind1 == ind2:
                        d2 = 0
                        Rs = 0
                        dis1 = "Km =", d2, "Rupee=", Rs
                        mess = messagebox.showinfo("APK", message=dis1)
                elif a in stat3 and b in stat3:
                    ind1 = stat3.index(a)
                    ind2 = stat3.index(b)
                    d = 0
                    for i in range(ind2 + 1):
                        d += Listd3[i]
                    d1 = 0
                    for j in range(ind1 + 1):
                        d1 += Listd3[j]
                    if ind1 < ind2:
                        d2 = d - d1
                        far1 = d2 // 50
                        far = ((far1) - 1) * 10
                        Rs = (far1 * 30) - far
                        dis10 = "Km =", d2, "Rupee=", Rs
                        mess = messagebox.showinfo("APK", message=dis10)
                    elif ind1 > ind2:
                        d2 = -(d - d1)
                        far1 = d2 // 50
                        far = ((far1) - 1) * 10
                        Rs = (far1 * 30) - far
                        dis11 = "Km =", d2, "Rupee=", Rs
                        mess = messagebox.showinfo("APK", message=dis11)
                    elif ind1 == ind2:
                        d2 = 0
                        Rs = 0
                        dis1 = "Km =", d2, "Rupee=", Rs
                        mess = messagebox.showinfo("APK", message=dis1)
                else:
                    mess = messagebox.showinfo("APK", message="NO DIRECT TRAIN AVAILABLE")
            def rout1():    #train timing details for availtrain page line 214 to 315
                global d1
                global a1
                d1 = stationf.get()
                a1 = stationt.get()
                r1 = ['coimbatore', 'tirupur', 'erode', 'salem', 'jolarpettai', 'katpadi', 'arakkonam', 'chennai']
                rr1 = ['chennai', 'arakkonam', 'katpadi', 'jolarpettai', 'salem', 'erode', 'tirupur', 'coimbatore']
                tm1 = ["6:20AM", "7:00AM", "7:45AM", "8:40AM", "10:30AM", "11:38AM", "12:30PM", "1:50PM"]
                tms1 = ["6:10AM", "7:05AM", "8:00AM", "9:20AM", "11:00AM", "12:00PM", "12:50PM", "2:05PM"]
                tm2 = ["6:00AM", "6:35AM", "7:15AM", "8:00AM", "9:35AM", "10:30AM", "11:05AM", "11:50AM"]
                tms2 = ["2:15PM", "3:00PM", "3:40PM", "4:40PM", "5:50PM", "6:40PM", "7:18PM", "8:15PM"]
                tm3 = ["12:15PM", "1:05PM:", "1:50PM", "2:57PM", "5:10PM", "6:30PM", "7:30PM", "9:35PM"]
                tms3 = ["2:35PM", "3:30PM", "4:15PM", "5:25PM", "7:10PM", "8:10PM", "9:00PM", "10:20PM"]
                tm4 = ["3:15PM", "4:00PM", "4:40PM", "5:40PM", "7:25PM", "8:30PM", "9:25PM", "10:50PM"]
                tms4 = ["9:05PM", "10:05PM", "10:55PM", "12:10AM", "1:45PM", "2:55AM", "3:45AM", "5:10AM"]
                tm5 = ["10:15PM", "11:10PM", "11:50PM", "12:50AM", "2:35AM", "3:50AM", "4:40AM", "6:25AM"]
                tms5 = ["10:00PM", "10:55PM", "11:55PM", "1:10AM", "2:50AM", "3:45AM", "4:35AM", "6:00AM"]
                tm6 = ["10:50PM","11:35PM","12:25AM","1:20AM","3:20AM","4:30AM","5:20AM","7:00AM"]
                tms6 = ["11:15PM", "12:38AM", "1:30 AM", "3:30AM", "5:20AM", "6:35AM", "7:25AM", "8:30 AM"]
                r2 = ['chennaiegmore', 'tambaram', 'chengalpattu', 'melmaruvathur', 'villupuram', 'virudhachalam',
                      'tiruchirappalli', 'dindigul', 'madurai', 'virudhunagar', 'tirunelveli', 'nagercoil',
                      'kanniyakumari']
                rr2 = ['kanniyakumari', 'nagercoil', 'tirunelveli', 'virudhunagar', 'madurai', 'dindigul',
                       'tiruchirappalli',
                       'virudhachalam', 'villupuram', 'melmaruvathur', 'chengalpattu', 'tambaram', 'chennaiegmore']
                tm7 = ["5:20PM", "5:50PM", "6:20PM", "6:45PM", "7:55PM", "8:40PM", "10:25PM", "11:40PM", "12:55AM", "1:35AM",
                       "3:20AM", "4:55AM", "5:35AM"]
                tms7 = ["6:55AM", "7:30AM", "9:28AM", "11:20AM", "12:10AM", "1:15AM", "2:55AM", "4:40AM", "5:35AM",
                        "6:40AM", "7:10AM", "7:50AM", "8:25AM"]
                tm8 = ["9:45AM", "10:15AM", "10:45AM", "11:10AM", "12:15PM", "12:55PM", "3:00PM", "4:25PM", "5:40PM",
                       "6:30PM", "8:35PM", "10:35PM","11:10PM"]
                tms8 = ["5:50PM", "6:10PM", "7:30PM", "9:10PM", "10:05PM", "11:00PM", "12:30 AM", "2:00AM", "3:20AM",
                        "4:20AM", "4:50AM", "3:20AM", "6:30AM"]
                tm9 = ["7:50PM", "8:20PM", "8:50PM", "9:20PM", "10:30PM", "11:10PM", "1:00AM", "2:17AM", "3:20AM", "4:10AM",
                       "6:05AM", "7:40AM","8:05AM"]
                tms9 = ["5:00PM", "5:30PM", "7:00PM", "8:50PM", "9:50PM", "10:50PM", "12:15AM", "1:45AM", "3:00AM",
                        "4:05AM", "4:40AM", "5:15AM", "6:10AM"]
                r3 = ['chennaiegmore', 'tambaram', 'chengalpattu', 'melmaruvathur', 'villupuram', 'mayiladuturai',
                      'kumbakonam','thanjavur', 'tiruchirappalli', 'dindigul', 'madurai', 'virudhunagar', 'tirunelveli', 'nagercoil',
                      'kanniyakumari']
                rr3 = ['kanniyakumari', 'nagercoil', 'tirunelveli', 'virudhunagar', 'madurai', 'dindigul',
                       'tiruchirappalli', 'thanjavur', 'kumbakonam',
                       'mayiladuturai', 'villupuram', 'melmaruvathur', 'chengalpattu', 'tambaram', 'chennaiegmore']
                tm10 = ["10:30PM", "11:00PM", "11:30PM", "12:00AM", "12:50AM", "3:55AM", "4:25AM", "5:00AM",
                       "6:10AM", "7:20AM", "8:30AM", "9:10AM", "11:05AM", "12:45PM","1:20PM"]
                tms10 = ["3:15PM", "3:50PM", "5:15PM", "6:45PM", "7:40PM", "9:00PM", "10:25PM", "11:20PM", "11:50PM",
                         "12:35AM", "3:10AM","4:10AM","4:35AM", "5:50AM", "7:00AM"]
                if d1 in r1 and a1 in r1:
                    indd1 = r1.index(d1)
                    indd2 = r1.index(a1)
                    if indd1<indd2:
                        t1 = tm1[indd1], '-', tm1[indd2]
                        t2 = tm2[indd1], '-', tm2[indd2]
                        t3 = tm3[indd1], '-', tm3[indd2]
                        t4 = tm4[indd1], '-', tm4[indd2]
                        t5 = tm5[indd1], '-', tm5[indd2]
                        t6 = tm6[indd1], '-', tm6[indd2]
                        mess100 = "20644 Vande Bharat exp ", t2, "\n12680 Chennai Intercity Sf exp ", t1, "\n13352 Dhanbad Express", t3, "\n12676  Kovai Sf Express ", t4, "\n12672 Nilagiri Sf Express ", t5, "\n12674 Cheran Sf Express ", t6
                    else:
                        indd1 = rr1.index(d1)
                        indd2 = rr1.index(a1)
                        t1 = tms1[indd1], '-', tms1[indd2]
                        t2 = tms2[indd1], '-', tms2[indd2]
                        t3 = tms3[indd1], '-', tms3[indd2]
                        t4 = tms4[indd1], '-', tms4[indd2]
                        t5 = tms5[indd1], '-', tms5[indd2]
                        t6 = tms6[indd1], '-', tms6[indd2]
                        pass
                        mess100 = "12675 Kovai Sf exp ",t1,"\n20643 Vande Bharat exp",t2,"\n12679 Coimbatore Intercity Sf exp",t3,"\n12671 Nilgiri Sf exp",t4,"\n12673 Cheran Sf exp",t5,"\n13351 Alappuzha exp",t6
                    lbl = messagebox.showinfo('APK',
                                              message=mess100)
                elif d1 in r2 and a1 in r2:
                    indd1 = r2.index(d1)
                    indd2 = r2.index(a1)
                    if indd1 < indd2:
                        t7 = tm7[indd1], '-', tm7[indd2]
                        t8 = tm8[indd1], '-', tm8[indd2]
                        t9 = tm9[indd1], '-', tm9[indd2]
                        mess101 = "12633 Kanniyakumari Sf Exp ", t8, "\n16127 Guruvayur Exp", t7, "\n20635 Ananthapuri Sf exp ", t9,
                    else:
                        indd1 = rr2.index(d1)
                        indd2 = rr2.index(a1)
                        t7 = tms7[indd1], '-', tms7[indd2]
                        t8 = tms8[indd1], '-', tms8[indd2]
                        t9 = tms9[indd1], '-', tms9[indd2]
                        mess101 = "16128 Chennai Egmore exp ",t8,"\n20636 Ananthapuri Sf exp",t7,"\n12634 Chennai Egmore Sf exp",t9
                    lbl2 = messagebox.showinfo('APK',
                                               message=mess101)
                elif d1 in r3 and a1 in r3:
                    indd1 = r3.index(d1)
                    indd2 = r3.index(a1)
                    if indd1 < indd2:
                        t10 = tm10[indd1], '-', tm10[indd2]
                        mess102 = "20691 Antyodaya Sf exp",t10
                    else:
                        indd1 = rr3.index(d1)
                        indd2 = rr3.index(a1)
                        t10 = tms10[indd1], '-', tms10[indd2]
                        mess102 = "20692 Antyodaya Sf exp",t10
                    lbl2 = messagebox.showinfo('APK',message=mess102)
                else:
                    lbl3 = messagebox.showinfo('APK', message="NO DIRECT TRAINS AVAILABLE!")
            btn2 = Button(p, text="CHECK AVAILABLE TRAINS", height=1, width=22, fg="blue", command=rout1)  #button for check availtrain
            btn2.focus_set()
            btn2.place(x=480, y=552)
            btn1 = Button(p, text="GET FARE", height=1, width=10, fg="green", command=fan)   #button for fare
            btn1.place(x=390, y=552)
            btn3 = Button(p, text="Back", height=1, width=4, command=totab3, fg="red")   #button for home in line 28
            btn3.place(x=650, y=552)
        def hist(): #to booking history line 323 to 553
            btnn10.destroy()
            btnn40.destroy()
            btnn20.destroy()
            btnn30.destroy()
            btnn40.destroy()
            btnn50.destroy()
            labb10.destroy()
            labb20.destroy()
            global font2
            global ent
            global lbl1
            global but
            global buto
            global can
            global cann1
            myfont2 = Font(family='Times New Roman', size=20, weight='bold')
            can = Canvas(p,width=850,height=850,bg="orange")
            can.place(x=0,y=0)
            can.create_image(0,0,image=image_4,anchor="nw")
            def showlist(): #show booking details line 343 to 390
                global can3
                global can4
                global can5
                global can6
                global can7
                global can8
                global can9
                global can10
                global can11
                global can12
                global can13
                global can14
                global can15
                global can16
                global can17
                global can18
                global can19
                global can20
                global can21
                global can22
                global can23
                global can24
                can3 = can.create_text(50, 400, text="From  :", font=myfont2, fill="white")
                can4 = can.create_text(400, 400, text="To   :", font=myfont2, fill="white")
                can5 = can.create_text(65, 430, text="Train no :", font=myfont2, fill="white")
                can6 = can.create_text(410, 430, text="Class  :", font=myfont2, fill="white")
                can7 = can.create_text(70, 460, text="Ticket no :", font=myfont2, fill="white")
                can8 = can.create_text(110, 490, text="Passenger name :", font=myfont2, fill="white")
                can9 = can.create_text(405, 490, text="Age :", font=myfont2, fill="white")
                can10 = can.create_text(55, 515, text="Gender :", font=myfont2, fill="white")
                can11 = can.create_text(110, 575, text="Time of Booking :", font=myfont2, fill="white")
                can12 = can.create_text(115, 545, text="Date of Depature :", font=myfont2, fill="white")
                can13 = can.create_text(455, 460, text="No of tickets  :", font=myfont2, fill="white")
                can14 = can.create_text(180, 400, text=let1, font=myfont2, fill="white")
                can15 = can.create_text(530, 400, text=let2, font=myfont2, fill="white")
                can16 = can.create_text(175, 435, text=let3, font=myfont2, fill="white")
                can17 = can.create_text(560, 430, text=let4, font=myfont2, fill="white")
                can18 = can.create_text(190, 460, text=let5, font=myfont2, fill="white")
                can19 = can.create_text(280, 490, text=let6, font=myfont2, fill="white")
                can20 = can.create_text(475, 490, text=let7, font=myfont2, fill="white")
                can21 = can.create_text(155, 515, text=let8, font=myfont2, fill="white")
                can22 = can.create_text(555, 460, text=let9, font=myfont2, fill="white")
                can23 = can.create_text(315, 545, text=let10, font=myfont2, fill="white")
                can24 = can.create_text(380, 575, text=let11, font=myfont2, fill="white")
            ent = Entry(p,font=myfont1)
            ent.place(x=270,y=255)
            cann1 = can.create_text(140,270, text="Enter Ticket no  :",font=myfont2,fill="white")
            def gett(): #to get value from csv line 391 to 549
                global lbl
                global but2
                a = ent.get()
                f = open("datastor24.csv", 'r')
                reader = csv.reader(f)
                chc = ''
                l1 = []
                for i in reader:
                    l1.append(i)
                    if i[4] == a:
                        global let1
                        global let2
                        global let3
                        global let4
                        global let5
                        global let6
                        global let7
                        global let8
                        global let9
                        global let10
                        global let11
                        try:
                            global can25
                            can.itemconfig(can25,text='')
                            but2.destroy()
                            let1 = i[0]
                            let2 = i[1]
                            let3 = i[2]
                            let4 = i[3]
                            let5 = i[4]
                            let6 = i[5]
                            let7 = i[6]
                            let8 = i[7]
                            let9 = i[8]
                            let10 = i[9]
                            let11 = i[10]
                            chc = chc + str(i)
                            showlist() #in line 343
                            def cancel():  #to cancel ticket line 430 to 466
                                if messagebox.askyesno('Cancel Ticket',message='Do you really want to cancel your ticket?')==True:
                                    can.itemconfig(can3, text='')
                                    can.itemconfig(can4, text='')
                                    can.itemconfig(can5, text='')

                                    can.itemconfig(can6, text='')
                                    can.itemconfig(can7, text='')
                                    can.itemconfig(can8, text='')
                                    can.itemconfig(can9, text='')
                                    can.itemconfig(can10, text='')
                                    can.itemconfig(can11, text='')
                                    can.itemconfig(can12, text='')
                                    can.itemconfig(can13, text='')
                                    can.itemconfig(can14, text='')
                                    can.itemconfig(can15, text='')
                                    can.itemconfig(can16, text='')
                                    can.itemconfig(can17, text='')
                                    can.itemconfig(can18, text='')
                                    can.itemconfig(can19, text='')
                                    can.itemconfig(can20, text='')
                                    can.itemconfig(can21, text='')
                                    can.itemconfig(can22, text='')
                                    can.itemconfig(can23, text='')
                                    can.itemconfig(can24, text='')
                                    but2.destroy()
                                    c = 0
                                    for k in l1:
                                        if k[4] == a or k == []:
                                            del l1[c]
                                        c += 1
                                    f1 = open("datastor24.csv", 'w', newline='')
                                    writer = csv.writer(f1)
                                    for i in l1:
                                        writer.writerow(i)
                                    but2.destroy()
                                else:
                                    pass
                            but2 = Button(p, text="Cancel Ticket?", command=cancel,borderwidth=0,bg="orange",font=myfont1)
                            but2.place(x=400,y=505)
                        except NameError:
                            let1 = i[0]
                            let2 = i[1]
                            let3 = i[2]
                            let4 = i[3]
                            let5 = i[4]
                            let6 = i[5]
                            let7 = i[6]
                            let8 = i[7]
                            let9 = i[8]
                            let10 = i[9]
                            let11 = i[10]
                            chc = chc + str(i)
                            showlist() #in line 343
                            def cancel():
                                if messagebox.askyesno('Cancel Ticket',message='Do you really want to cancel your ticket?')==True:
                                    can.itemconfig(can3, text='')
                                    can.itemconfig(can4, text='')
                                    can.itemconfig(can5, text='')
                                    can.itemconfig(can6, text='')
                                    can.itemconfig(can7, text='')
                                    can.itemconfig(can8, text='')
                                    can.itemconfig(can9, text='')
                                    can.itemconfig(can10, text='')
                                    can.itemconfig(can11, text='')
                                    can.itemconfig(can12, text='')
                                    can.itemconfig(can13, text='')
                                    can.itemconfig(can14, text='')
                                    can.itemconfig(can15, text='')
                                    can.itemconfig(can16, text='')
                                    can.itemconfig(can17, text='')
                                    can.itemconfig(can18, text='')
                                    can.itemconfig(can19, text='')
                                    can.itemconfig(can20, text='')
                                    can.itemconfig(can21, text='')
                                    can.itemconfig(can22, text='')
                                    can.itemconfig(can23, text='')
                                    can.itemconfig(can24, text='')
                                    but2.destroy()
                                    c = 0
                                    for k in l1:
                                        if k[4] == a or k == []:
                                            del l1[c]
                                        c += 1
                                    f1 = open("datastor24.csv", 'w', newline='')
                                    writer = csv.writer(f1)
                                    for i in l1:
                                        writer.writerow(i)
                                else:
                                    pass
                            but2 = Button(p, text="Cancel Ticket?", command=cancel, borderwidth=0, bg="orange",
                                          font=myfont1)
                            but2.place(x=400, y=505)
                if chc == '':
                    try:
                        but2.destroy()
                        can.itemconfig(can3, text='')
                        can.itemconfig(can4, text='')
                        can.itemconfig(can5, text='')
                        can.itemconfig(can6, text='')
                        can.itemconfig(can7, text='')
                        can.itemconfig(can8, text='')
                        can.itemconfig(can9, text='')
                        can.itemconfig(can10, text='')
                        can.itemconfig(can11, text='')
                        can.itemconfig(can12, text='')
                        can.itemconfig(can13, text='')
                        can.itemconfig(can14, text='')
                        can.itemconfig(can15, text='')
                        can.itemconfig(can16, text='')
                        can.itemconfig(can17, text='')
                        can.itemconfig(can18, text='')
                        can.itemconfig(can19, text='')
                        can.itemconfig(can20, text='')
                        can.itemconfig(can21, text='')
                        can.itemconfig(can22, text='')
                        can.itemconfig(can23, text='')
                        can.itemconfig(can24, text='')
                        can25 = can.create_text(320, 475, text="Record not found", font=myfont1, fill="white")
                    except NameError:
                        can25 = can.create_text(320, 475, text="Record not found", font=myfont1, fill="white")
            but = Button(p, text='check train', command=gett,font=myfont1)
            but.place(x=250,y=305)
            buto = Button(p,text="Back",command=totab4)
            buto.place(x=650,y=560)
        def update_image_in_label():  # to book train line 554 to 983
            label_pic.config(image=image_2)  #update image
            btnn10.destroy()
            btnn40.destroy()
            btnn20.destroy()
            btnn30.destroy()
            btnn40.destroy()
            btnn50.destroy()
            labb10.destroy()
            labb20.destroy()
            global btnnn1
            global btnnn2
            global btnnn3
            global det1
            global en1
            global det2
            global en2
            global det3
            global en3
            global det4
            global en4
            global det5
            global en5
            global det6
            global en6
            global det8
            global en8
            global det9
            global en9
            global det10
            global en10
            global myfont
            global myfont1
            global myfont2
            myfont = Font(family='Algerian', size=24, weight='bold')   #font
            myfont1 = Font(family='Algerian', size=15, weight='bold')  #font
            stationlist = ['coimbatore', 'tirupur', 'erode', 'salem', 'jolarpettai', 'katpadi', 'arakkonam', 'chennai']
            stationlist1 = ['chennaiegmore', 'tambaram', 'chengalpattu', 'melmaruvathur', 'villupuram', 'virudhachalam',
                            'tiruchirappalli', 'dindigul', 'madurai', 'virudhunagar', 'tirunelveli', 'nagercoil',
                            'kanniyakumari']
            stationlist2 = ['chennaiegmore', 'tambaram', 'chengalpattu', 'melmaruvathur', 'villupuram', 'mayiladuturai', 'kumbakonam',
                            'thanjavur', 'tiruchirappalli', 'dindigul', 'madurai', 'virudhunagar', 'tirunelveli', 'nagercoil','kanniyakumari']
            trnlist1 = ['12676', '12672', '12674', '12680', '13352', '20644']
            trnlist21 = ['12675','20634','12679','12671','12673','13351']
            trnlist2 = ['12633', '20635', '16127']
            trnlist22 = ['16128','20636','12634']
            trnlist3 = ['20691']
            trnlist23 = ['20691']
            age=[]
            for i in range(18,91):  #append age to age verification
                age.append(str(i))
            def book_train(): #checking correct details for booking train line 605 to 799
                if en1.get() == "" or en2.get() == "" or en3.get() == "" or en4.get() == "" or en5.get() == "" or en6.get() == "" or en8.get() == "" or en9.get() == "" or en10.get() == "":
                    mess0 = messagebox.showwarning("APK", message="Please fill the details")
                else:
                    if en1.get() not in stationlist and en1.get() not in stationlist1 and en1.get() not in stationlist2:
                        mess2 = messagebox.showwarning("APK", message="Please enter correct 1 station")
                    elif en2.get() not in stationlist and en2.get() not in stationlist1 and en2.get() not in stationlist2:
                        mess3 = messagebox.showwarning("APK", message="Please enter correct 2 station")
                    elif en1.get() in stationlist and en2.get() in stationlist and en3.get() not in trnlist1 and en3.get() not in trnlist21:
                        mess5 = messagebox.showerror("APK", message="Please enter correct train no 1")
                    elif (en1.get() in stationlist1 and en2.get() in stationlist1 and en3.get() not in trnlist2 and en3.get() not in trnlist22) and (en1.get() in stationlist2 and en2.get() in stationlist2 and en3.get() not in trnlist3 and en3.get() not in trnlist23):
                        mess5 = messagebox.showerror("APK", message="Please enter correct train no 2")
                    #elif en1.get() in stationlist2 and en2.get() in stationlist2 and en3.get() not in trnlist3 and en3.get() not in trnlist23:
                    #    mess6 = messagebox.showerror("APK", message="Please enter correct train no 3")
                    elif en5.get() not in age:
                        mess5 = messagebox.showerror("APK", message="Enter Valid Age")
                    elif en1.get() in stationlist or stationlist1 or stationlist2 and en2.get() in stationlist or stationlist1 or stationlist2 and en3.get() in trnlist1 or en3.get() in trnlist2 or en3.get() in trnlist3:
                        global lis
                        lis = []  # for append ticket no
                        def randnum():  # for ticket number line 415 to 424
                            a = random.randrange(4, 9)
                            b = random.randrange(0, 9)
                            c = random.randrange(0, 9)
                            d = random.randrange(0, 9)
                            e = random.randrange(0, 9)
                            f = random.randrange(0, 9)
                            global ticno
                            ticno = str(a) + str(b) + str(c) + str(d) + str(e) + str(f)
                            lis.append(ticno)
                        randnum() #in line 624
                        if ticno in lis:
                            file = open('24.csv', 'a', newline="")
                            writer = csv.writer(file)
                            writer.writerow(lis)
                            file.close()
                        else:
                            randnum()  #in line 624
                        def rail():   #calculate distance and fare for booking ticket line 428 to 522
                            global Rs
                            stat1 = ['coimbatore', 'tirupur', 'erode', 'salem', 'jolarpettai', 'katpadi', 'arakkonam',
                                     'chennai']
                            Listd1 = [0, 50, 50, 60, 120, 85, 61, 68]
                            stat2 = ['chennaiegmore', 'tambaram', 'chengalpattu', 'melmaruvathur', 'villupuram',
                                     'virudhachalam',
                                     'tiruchirappalli',
                                     'dindigul', 'madurai', 'virudhunagar', 'tirunelveli', 'nagercoil', 'kanniyakumari']
                            Listd2 = [0, 24, 31, 30, 67, 55, 123, 94, 63, 43, 114, 73, 16]
                            stat3 = ['chennaiegmore', 'tambaram', 'chengalpattu', 'melmaruvathur', 'villupuram',
                                     'mayiladuturai',
                                     'kumbakonam', 'thanjavur', 'tiruchirappalli', 'dindigul', 'madurai',
                                     'virudhunagar', 'tirunelveli', 'nagercoil',
                                     'kanniyakumari']
                            Listd3 = [0, 24, 31, 36, 67, 123, 31, 50, 94, 63, 114, 73]
                            a = en1.get()
                            b = en2.get()
                            global m
                            m = int(en8.get())
                            claslist1 = ['2S-Second sitting','SL-Sleeper','3A-3tier AC','2A-2tier AC','1st AC']
                            clas = en9.get()
                            inx = claslist1.index(clas)
                            if inx==0:
                                adfar = 0
                            elif inx==1:
                                adfar = 130
                            elif inx==2:
                                adfar = 700
                            elif inx==3:
                                adfar = 900
                            elif inx==4:
                                adfar = 1400
                            if a in stat1 and b in stat1:
                                ind1 = stat1.index(a)
                                ind2 = stat1.index(b)
                                d = 0
                                for i in range(ind2 + 1):
                                    d += Listd1[i]
                                d1 = 0
                                for j in range(ind1 + 1):
                                    d1 += Listd1[j]
                                if ind1 < ind2:
                                    d2 = d - d1
                                    far1 = d2 // 50
                                    far = (far1 - 1) * 10
                                    Rs = ((far1 * 30) - far)+adfar
                                    dis1 = "Km =", d2, "Rupee=", Rs*m
                                elif ind1 == ind2:
                                    d2 = 0
                                    Rs = 0
                                    dis1 = "Km =", d2, "Rupee=", Rs*m
                                else:
                                    d2 = -(d - d1)
                                    far1 = d2 // 50
                                    far = (far1 - 1) * 10
                                    Rs = ((far1 * 30) - far)+adfar
                                    dis1 = "Km =", d2, "Rupee=", Rs*m
                            elif a in stat3 and b in stat3:
                                ind1 = stat3.index(a)
                                ind2 = stat3.index(b)
                                d = 0
                                for i in range(ind2 + 1):
                                    d += Listd3[i]
                                d1 = 0
                                for j in range(ind1 + 1):
                                    d1 += Listd3[j]
                                if ind1 < ind2:
                                    d2 = d - d1
                                    far1 = d2 // 50
                                    far = ((far1) - 1) * 10
                                    Rs = ((far1 * 30) - far)+adfar
                                    dis10 = "Km =", d2, "Rupee=", Rs*m
                                elif ind1 > ind2:
                                    d2 = -(d - d1)
                                    far1 = d2 // 50
                                    far = ((far1) - 1) * 10
                                    Rs = ((far1 * 30) - far)+adfar
                                    dis11 = "Km =", d2, "Rupee=", Rs*m
                                elif ind1 == ind2:
                                    d2 = 0
                                    Rs = 0
                                    dis1 = "Km =", d2, "Rupee=", Rs*m
                            elif a in stat2 and b in stat2:
                                ind1 = stat2.index(a)
                                ind2 = stat2.index(b)
                                d = 0
                                for i in range(ind2 + 1):
                                    d += Listd2[i]
                                d1 = 0
                                for j in range(ind1 + 1):
                                    d1 += Listd2[j]
                                if ind1 < ind2:
                                    d2 = d - d1
                                    far1 = d2 // 50
                                    far = ((far1) - 1) * 10
                                    Rs = ((far1 * 30) - far)+adfar
                                    dis10 = "Km =", d2, "Rupee=", Rs*m
                                elif ind1 > ind2:
                                    d2 = -(d - d1)
                                    far1 = d2 // 50
                                    far = ((far1) - 1) * 10
                                    Rs = ((far1 * 30) - far)+adfar
                                    dis11 = "Km =", d2, "Rupee=", Rs*m
                                elif ind1 == ind2:
                                    d2 = 0
                                    Rs = 0
                                    dis1 = "Km =", d2, "Rupee=", Rs*m
                                else:
                                    mess = messagebox.showinfo("APK", message="NO DIRECT TRAIN AVAILABLE")
                        rail()  #in line 642
                        a=lis[0]   # get ticket no in list
                        fa = Rs*m
                        mess10 = "fare=",fa,"your Ticket Has Booked and Ticket No=",lis[0]
                        bal = []
                        def rebal():    #rewrite the balance and writing details for csv file line 757 to 760
                            with open("wallet.csv", 'w') as w:
                                write = csv.writer(w)
                                write.writerow(bal)
                        with open("wallet.csv", 'r') as k:
                            read = csv.reader(k)
                            for i in read:
                                bu = i[0]
                                ru = int(bu) - fa
                                if ru<10:
                                    break
                                else:
                                    bal.append(ru)
                                    rebal()  #in line 757
                                    break
                        def det1(): #checking for wallet balance line 772 to 797
                            if ru < 10:
                                mess=messagebox.showerror('APK',"recharge Wallet")
                            else:
                                time1=strftime("%a,%d %b %Y %H:%M:%S")
                                head = ['from', 'to', 'train no', 'class', 'ticketno', 'passenger name',
                                        'age', 'gender',
                                        'no of tickets', 'date of depature','booking time']
                                f = open("datastor24.csv", 'a', newline='')
                                dlist = [en1.get(), en2.get(), en3.get(), en9.get(), ticno, en4.get(), en5.get(),
                                         en6.get(), en8.get(), [en10.get()],time1]
                                mess1 = messagebox.showinfo('APK', message=mess10)
                                # delete for not rebook for many times
                                en1.delete(0, END)
                                en2.delete(0, END)
                                en3.delete(0, END)
                                en4.delete(0, END)
                                en5.delete(0, END)
                                en6.delete(0, END)
                                en8.delete(0, END)
                                en9.delete(0, END)
                                en10.delete(0, END)
                                writer0 = csv.writer(f)
                                writer0.writerow(dlist)
                                f.close()
                        det1()  #in line 772
                    else:
                        mess4 = messagebox.showinfo("PK", message="SORRY!! No Direct Train Available")
            def rout2():   #calculate train details for check avail train in booking process line 800 to 902
                global d1
                global a1
                d1 = en1.get()
                a1 = en2.get()
                r1 = ['coimbatore', 'tirupur', 'erode', 'salem', 'jolarpettai', 'katpadi', 'arakkonam', 'chennai']
                rr1 = ['chennai', 'arakkonam', 'katpadi', 'jolarpettai', 'salem', 'erode', 'tirupur', 'coimbatore']
                tm1 = ["6:20AM", "7:00AM", "7:45AM", "8:40AM", "10:30AM", "11:38AM", "12:30PM", "1:50PM"]
                tms1 = ["6:10AM", "7:05AM", "8:00AM", "9:20AM", "11:00AM", "12:00PM", "12:50PM", "2:05PM"]
                tm2 = ["6:00AM", "6:35AM", "7:15AM", "8:00AM", "9:35AM", "10:30AM", "11:05AM", "11:50AM"]
                tms2 = ["2:15PM", "3:00PM", "3:40PM", "4:40PM", "5:50PM", "6:40PM", "7:18PM", "8:15PM"]
                tm3 = ["12:15PM", "1:05PM:", "1:50PM", "2:57PM", "5:10PM", "6:30PM", "7:30PM", "9:35PM"]
                tms3 = ["2:35PM", "3:30PM", "4:15PM", "5:25PM", "7:10PM", "8:10PM", "9:00PM", "10:20PM"]
                tm4 = ["3:15PM", "4:00PM", "4:40PM", "5:40PM", "7:25PM", "8:30PM", "9:25PM", "10:50PM"]
                tms4 = ["9:05PM", "10:05PM", "10:55PM", "12:10AM", "1:45PM", "2:55AM", "3:45AM", "5:10AM"]
                tm5 = ["10:15PM", "11:10PM", "11:50PM", "12:50AM", "2:35AM", "3:50AM", "4:40AM", "6:25AM"]
                tms5 = ["10:00PM", "10:55PM", "11:55PM", "1:10AM", "2:50AM", "3:45AM", "4:35AM", "6:00AM"]
                tm6 = ["10:50PM", "11:35PM", "12:25AM", "1:20AM", "3:20AM", "4:30AM", "5:20AM", "7:00AM"]
                tms6 = ["11:15PM", "12:38AM", "1:30 AM", "3:30AM", "5:20AM", "6:35AM", "7:25AM", "8:30 AM"]
                r2 = ['chennaiegmore', 'tambaram', 'chengalpattu', 'melmaruvathur', 'villupuram', 'virudhachalam',
                      'tiruchirappalli', 'dindigul', 'madurai', 'virudhunagar', 'tirunelveli', 'nagercoil',
                      'kanniyakumari']
                rr2 = ['kanniyakumari', 'nagercoil', 'tirunelveli', 'virudhunagar', 'madurai', 'dindigul',
                       'tiruchirappalli',
                       'virudhachalam', 'villupuram', 'melmaruvathur', 'chengalpattu', 'tambaram', 'chennaiegmore']
                tm7 = ["5:20PM", "5:50PM", "6:20PM", "6:45PM", "7:55PM", "8:40PM", "10:25PM", "11:40PM", "12:55AM",
                       "1:35AM","3:20AM", "4:55AM", "5:35AM"]
                tms7 = ["6:55AM", "7:30AM", "9:28AM", "11:20AM", "12:10AM", "1:15AM", "2:55AM", "4:40AM", "5:35AM",
                        "6:40AM", "7:10AM", "7:50AM", "8:25AM"]
                tm8 = ["9:45AM", "10:15AM", "10:45AM", "11:10AM", "12:15PM", "12:55PM", "3:00PM", "4:25PM", "5:40PM",
                       "6:30PM", "8:35PM", "10:35PM", "11:10PM"]
                tms8 = ["5:50PM", "6:10PM", "7:30PM", "9:10PM", "10:05PM", "11:00PM", "12:30 AM", "2:00AM", "3:20AM",
                        "4:20AM", "4:50AM", "3:20AM", "6:30AM"]
                tm9 = ["7:50PM", "8:20PM", "8:50PM", "9:20PM", "10:30PM", "11:10PM", "1:00AM", "2:17AM", "3:20AM",
                       "4:10AM","6:05AM", "7:40AM", "8:05AM"]
                tms9 = ["5:00PM", "5:30PM", "7:00PM", "8:50PM", "9:50PM", "10:50PM", "12:15AM", "1:45AM", "3:00AM",
                        "4:05AM", "4:40AM", "5:15AM", "6:10AM"]
                r3 = ['chennaiegmore', 'tambaram', 'chengalpattu', 'melmaruvathur', 'villupuram', 'mayiladuturai',
                      'kumbakonam', 'thanjavur', 'tiruchirappalli', 'dindigul', 'madurai', 'virudhunagar',
                      'tirunelveli', 'nagercoil',
                      'kanniyakumari']
                rr3 = ['kanniyakumari', 'nagercoil', 'tirunelveli', 'virudhunagar', 'madurai', 'dindigul',
                       'tiruchirappalli', 'thanjavur', 'kumbakonam',
                       'mayiladuturai', 'villupuram', 'melmaruvathur', 'chengalpattu', 'tambaram', 'chennaiegmore']
                tm10 = ["10:30PM", "11:00PM", "11:30PM", "12:00AM", "12:50AM", "3:55AM", "4:25AM", "5:00AM",
                        "6:10AM", "7:20AM", "8:30AM", "9:10AM", "11:05AM", "12:45PM", "1:20PM"]
                tms10 = ["3:15PM", "3:50PM", "5:15PM", "6:45PM", "7:40PM", "9:00PM", "10:25PM", "11:20PM", "11:50PM",
                         "12:35AM", "3:10AM", "4:10AM", "4:35AM", "5:50AM", "7:00AM"]
                if d1 in r1 and a1 in r1:
                    indd1 = r1.index(d1)
                    indd2 = r1.index(a1)
                    if indd1 < indd2:
                        t1 = tm1[indd1],'-',tm1[indd2]
                        t2 = tm2[indd1],'-',tm2[indd2]
                        t3 = tm3[indd1],'-',tm3[indd2]
                        t4 = tm4[indd1],'-',tm4[indd2]
                        t5 = tm5[indd1],'-',tm5[indd2]
                        t6 = tm6[indd1],'-',tm6[indd2]
                        mess100 = "20644-->Vande_Bharat_exp==>",t2,"\n12680-->Chennai_Intercity_Sf_exp==>",t1,"\n13352-->Dhanbad_Express==>",t3,"\n12676-->Kovai_Sf_Express==>",t4,"\n12672-->Nilagiri_Sf_Express==>",t5,"\n12674-->Cheran_Sf_Express==>",t6
                    else:
                        indd1 = rr1.index(d1)
                        indd2 = rr1.index(a1)
                        t1 = tms1[indd1], '-', tms1[indd2]
                        t2 = tms2[indd1], '-', tms2[indd2]
                        t3 = tms3[indd1], '-', tms3[indd2]
                        t4 = tms4[indd1], '-', tms4[indd2]
                        t5 = tms5[indd1], '-', tms5[indd2]
                        t6 = tms6[indd1], '-', tms6[indd2]
                        pass
                        mess100 = "12675 Kovai Sf exp ", t1, "\n20643 Vande Bharat exp", t2, "\n12679 Coimbatore Intercity Sf exp", t3, "\n12671 Nilgiri Sf exp", t4, "\n12673 Cheran Sf exp", t5, "\n13351 Alappuzha exp", t6
                    lbl = messagebox.showinfo('APK',
                                              message=mess100)
                elif d1 in r2 and a1 in r2:
                    indd1 = r2.index(d1)
                    indd2 = r2.index(a1)
                    if indd1 < indd2:
                        t7 = tm7[indd1], '-', tm7[indd2]
                        t8 = tm8[indd1], '-', tm8[indd2]
                        t9 = tm9[indd1], '-', tm9[indd2]
                        mess101 = "12633 Kanniyakumari Sf Exp ", t8, "\n16127 Guruvayur Exp", t7, "\n20635 Ananthapuri Sf exp ", t9,
                    else:
                        indd1 = rr2.index(d1)
                        indd2 = rr2.index(a1)
                        t7 = tms7[indd1], '-', tms7[indd2]
                        t8 = tms8[indd1], '-', tms8[indd2]
                        t9 = tms9[indd1], '-', tms9[indd2]
                        mess101 = "16128 Chennai Egmore exp ", t8, "\n20636 Ananthapuri Sf exp", t7, "\n12634 Chennai Egmore Sf exp", t9
                    lbl2 = messagebox.showinfo('APK',
                                               message=mess101)
                elif d1 in r3 and a1 in r3:
                    indd1 = r3.index(d1)
                    indd2 = r3.index(a1)
                    if indd1 < indd2:
                        t10 = tm10[indd1], '-', tm10[indd2]
                        mess102 = "20691 Antyodaya Sf exp", t10
                    else:
                        indd1 = rr3.index(d1)
                        indd2 = rr3.index(a1)
                        t10 = tms10[indd1], '-', tms10[indd2]
                        mess102 = "20692 Antyodaya Sf exp", t10
                    lbl2 = messagebox.showinfo('APK', message=mess102)
                else:
                    lbl3 = messagebox.showinfo('APK', message="NO DIRECT TRAINS AVAILABLE!")
            #details getting for booking
            det1 = Label(p, text="FROM:", bg='yellow', font=myfont)
            det1.place(x=10, y=10)
            en1 = Entry(p, font=myfont1, width=16)
            en1.place(x=120, y=10, height=40)
            det2 = Label(p, text="TO:", bg='yellow', font=myfont)
            det2.place(x=350, y=10)
            en2 = Entry(p, font=myfont1)
            en2.place(x=415, y=10, width=250, height=40)
            det3 = Label(p, text="TRAIN NO:", bg='yellow', font=myfont)
            det3.place(x=10, y=70)
            en3 = Entry(p, font=myfont, width=8)
            en3.place(x=350, y=70)
            det4 = Label(p, text="NAME:", bg='yellow', font=myfont)
            det4.place(x=10, y=150)
            en4 = Entry(p, font=myfont, width=15)
            en4.place(x=350, y=150)
            det5 = Label(p, text="AGE:", bg='yellow', font=myfont)
            det5.place(x=10, y=200)
            en5 = Entry(p, font=myfont, width=5)
            en5.place(x=350, y=200)
            det6 = Label(p, text="GENDER:", bg='yellow', font=myfont)
            det6.place(x=10, y=250)
            n = tk.StringVar()
            en6 = ttk.Combobox(p, font=myfont, textvariable=n, width=7)
            en6["value"] = ("MALE",
                            "FEMALE")
            en6.place(x=350, y=250)
            en6.current()
            det8 = Label(p, text="NO OF TICKET:", bg='yellow', font=myfont)
            det8.place(x=10, y=350)
            n = tk.StringVar()
            en8 = ttk.Combobox(p, font=myfont, textvariable=n, width=7)
            en8["value"] = (1,
                            2,
                            3,
                            4,
                            5,
                            6,
                            7)
            en8.place(x=350, y=350)
            en8.current()
            det9 = Label(p, text="CLASS", font=myfont, bg='yellow')
            det9.place(x=10, y=400)
            n = tk.StringVar()
            en9 = ttk.Combobox(p, font=myfont1, textvariable=n, width=15, height=40)
            en9['value'] = ('2S-Second sitting',
                            'SL-Sleeper',
                            '3A-3tier AC',
                            '2A-2tier AC',
                            '1st AC')
            en9.place(x=350, y=400)
            en9.current()
            def datepick(event):   #calendar for booking line 956 to 966
                global cal
                global a
                a = Toplevel()
                a.grab_set()
                a.title("DOD")
                a.geometry("250x220")
                cal = Calendar(a, selectmode="day", day=1, month=1, year=2025, date_pattern="dd/mm/yyyy")
                cal.place(x=0, y=0)
                but = Button(a, text="Submit", command=grab_date)  #in line 967
                but.place(x=100, y=190)
            def grab_date():  #insert date in booking when selected line 967 to 970
                en10.delete(0, END)
                en10.insert(0, cal.get_date()) #in line
                a.destroy()
            det10 = Label(p, text="DATE OF DEPATURE:\ndd/mm/yyyy", bg='yellow', font=myfont1)
            det10.place(x=10, y=450)
            en10 = Entry(p,font=myfont,width=15)
            en10.place(x=350,y=450)
            en10.bind("<1>", datepick)  #bind mouse click in line 956
            #buttons for book train,cancel,avil train
            btnnn1 = Button(p, text="BOOK TRAIN", bg='red', fg='white', height=2, width=10, command=book_train)  #in line 605
            btnnn1.focus_set()
            btnnn1.place(x=508, y=550)
            btnnn2 = Button(p, text='CANCEL', height=2, width=10, command=totab1, bg="red", fg="white")   #in line 52
            btnnn2.place(x=600, y=550)
            btnnn3=Button(p,text="SHOW AVAILABLE TRAIN",height=2,width=19,command=rout2,bg="red",fg="white")  #in line 800
            btnnn3.place(x=350,y=550)
        label_pic.config(image=image_1)  #update image for homepage
        labbb10.destroy()
        labbb20.destroy()
        but10.destroy()
        but20.destroy()
        enn10.destroy()
        enn20.destroy()
        butt10.destroy()
        def u_p():  #to home page line 992 to 1015
            global btnn10
            global btnn20
            global btnn30
            global btnn40
            global btnn50
            global labb10
            global labb20
            #button images
            btnn20 = Button(p, image=img, borderwidth=0, activebackground="orange", bg="orange",command=availtrain)  #in line 76
            btnn20.place(x=304, y=345)
            btnn40 = Button(p, image=img4, borderwidth=0, activebackground="orange", bg="orange",command=hist)  #in line 323
            btnn40.place(x=194, y=344)
            btnn10 = Button(p, image=image2, borderwidth=0, activebackground="orange", bg="orange",
                            command=update_image_in_label)   #in line 554
            btnn10.place(x=80, y=350)
            btnn30 = Button(p, image=img1, borderwidth=0, activebackground="orange", bg="orange", command=balcheck)  #in line 1016
            btnn30.place(x=420, y=350)
            btnn50 = Button(p, image=img2, borderwidth=0, command=totab0, bg="orange", activebackground="orange")  # in line 15
            btnn50.place(x=520, y=337)
            labb20 = Button(p, text="About Us", activebackground="blue", command=about, bg="orange")  #in line 839
            labb20.place(x=250, y=550)
            labb10 = Button(p, text="Contact Us", activebackground="blue", command=contact, bg="orange") #in line 836
            labb10.place(x=330, y=550)
        def balcheck():   #open new window for bal check line 1016 to 1044
            p = Toplevel()
            p.geometry("300x80")
            p.iconbitmap("train.ico")
            p.resizable(height=False, width=False)
            global myfont2
            myfont2 = Font(family="Helvetica", size=12, weight="bold")
            la1 = Label(p, text="Enter Password")
            la1.place(x=0, y=2)
            ennn1 = Entry(p, width=20, font=myfont2,show='*')
            def checkbal(): #check password to login line 1026 to 1036
                if ennn1.get() == "2627":
                    with open("wallet.csv", 'r') as red:
                        reader1=csv.reader(red)
                        for row1 in reader1:
                            amt=row1
                            break
                    mess4 = messagebox.showinfo("APK", message="Available balance= {}".format(row1))
                    p.destroy()
                else:
                    mess4 = messagebox.showerror("APK", message="Incorrect Password")
            def closewin():  #for close new window 1037 to 1038
                p.destroy()
            ennn1.place(x=20, y=20)
            buut1 = Button(p, text="Ok", command=checkbal)  #line 1026
            buut1.place(x=220, y=46)
            buut2 = Button(p, text="Cancel", command=closewin)  #line 1037
            buut2.place(x=250, y=45)
            p.mainloop()
        global btnn1
        global btnn2
        global btnn3
        global btnn4
        global btnn5
        global labb1
        global labb2
        def contact():     #information line 1052 to 1054
            ms = messagebox.showinfo(title="PK",
                                     message="2403717673821039@cit.edu.in\n2403717673821024@cit.edu.in\n2403717673821037@cit.edu.in\n2403717673821050@cit.edu.in")
        def about():     #information line 1055 to 1057
            ms1 = messagebox.showinfo(title='PK',
                                      message='Created by\n\nShreeAnguarunachalam\nPranavbala\nKavinraj\nParameshrajan')
        #images for button
        image6 = Image.open("bookhistory-removebg-preview.png")
        rei4 = image6.resize((100, 90))
        img4 = ImageTk.PhotoImage(rei4)
        image2 = PhotoImage(file="bookmytrain.png")
        image3 = Image.open("avaitrain-removebg-preview.png")
        rei = image3.resize((100, 90))
        img = ImageTk.PhotoImage(rei)
        image5 = Image.open("quit button1.png")
        rei2 = image5.resize((110, 110))
        img2 = ImageTk.PhotoImage(rei2)
        image4 = Image.open("wallet-removebg-preview.png")
        rei1 = image4.resize((100, 80))
        img1 = ImageTk.PhotoImage(rei1)
        u_p()  #in line 992
    #create a window
    p=tk.Tk()
    p.title("APK")  #title
    p.geometry("700x600")  #size of window
    p.resizable(height=False,width=False)   #not resizalble
    p.configure(bg="orange")    #background colour
    p.iconbitmap("train.ico")   #icon for window
    #images to upadate for new pages
    #image 1
    image__0 = Image.open("trainlogoo-removebg-preview.png")
    rei0 = image__0.resize((200, 200))
    image_0 = ImageTk.PhotoImage(rei0)
    #image2
    image0 = Image.open("trainlogo-removebg-preview.png")
    rei0 = image0.resize((400, 350))
    image_1 = ImageTk.PhotoImage(rei0)
    #image3
    image_2 = tk.PhotoImage(file="train-railway-icon-isolated-on-white-background-vector.png")
    ip_1 = Image.open("ft_page1-removebg-preview.png")
    ip_2 = ip_1.resize((700,600))
    image_3 = ImageTk.PhotoImage(ip_2)
    imag4=Image.open("bookhist.png")
    ip_3 = imag4.resize((700,600))
    image_4=ImageTk.PhotoImage(ip_3)
    label_pic = tk.Label(p, image=image_0, bg="orange")
    label_pic.pack(pady=10)
    def u_p1(): #login page line 1099 to 1120
        global labbb10
        global labbb20
        global enn10
        global enn20
        global but10
        global but20
        global butt10
        labbb10 = Label(p, text='Login :', bg="yellow", font=myfont)
        labbb10.place(x=98, y=250)
        labbb20 = Label(p, text="Password :", bg="yellow", font=myfont)
        labbb20.place(x=20, y=300)
        enn10 = Entry(p, font=myfont1, width=27)
        enn10.place(x=225, y=250)
        enn20 = Entry(p, font=myfont1, width=25,show="X")
        enn20.place(x=225, y=300)
        but20 = Button(p, image=imgg2, borderwidth=0, command=quit, bg="orange", activebackground="orange")  # close code
        but20.place(x=380, y=399)
        but10 = Button(p, image=imgg1, borderwidth=0, activebackground="orange", bg="orange", command=logdet)  # in line 1135
        but10.place(x=250, y=400)
        butt10 = Button(p, image=img11, borderwidth=0, bg="white", activebackground="white", height=31, command=show) # in line 1121
        butt10.place(x=652, y=301)
    def show():   #to show password line 1121 to 1123
        enn20.configure(show='')
        butt10.configure(image=img22,command=hide) # in line 1124
    def hide():   #to hide password line 1124 to 1126
        enn20.configure(show="X")
        butt10.configure(image=img11,command=show)  #in line 1121
    myfont = Font(family='Algerian', size=24, weight='bold')
    myfont1 = Font(family='Algerian', size=20, weight='bold')
    img1 = Image.open("hidelogo.png")  #hide image for button
    res = img1.resize((30, 30))
    img11 = ImageTk.PhotoImage(res)
    img2 = Image.open("showlogo.png")  #show image for button
    res1 = img2.resize((30,30))
    img22 = ImageTk.PhotoImage(res1)
    def logdet():  #login details id,pass line 1135 to 1143
        if enn10.get()== "24@cit.edu.in" or enn10.get()=="39@cit.edu.in" or enn10.get()=="37@cit.edu.in" or enn10.get()=="50@cit.edu.in":
            if enn20.get()=="1024" or "1037" or "1039" or "1050":
                mess=messagebox.showinfo("APK",message="LOGIN SUCCESSFUL")
                tab1()  #to home page in line 27
            else:
                mess=messagebox.showerror("APK",message="PASSWORD INCORRECT")
        else:
            mess=messagebox.showerror('APK',message="NO USER NAME")
    ima1 = Image.open("quit button1.png")
    re2 = ima1.resize((125, 125))
    imgg2 = ImageTk.PhotoImage(re2)
    ima = Image.open("log2-removebg-preview.png")
    re1 = ima.resize((120, 120))
    imgg1 = ImageTk.PhotoImage(re1)
    u_p1()  #to home page in line 1099
    p.mainloop()
tab0()