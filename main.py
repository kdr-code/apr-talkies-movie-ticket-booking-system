# -*- coding: utf-8 -*-
"""
Created on Tue Aug  1 21:07:17 2023

@author: Anandini Sahu
"""

# Main program

#Modules
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
from ttkthemes import ThemedStyle
import mysql.connector as sc

#SQL connection
sqlpw = 'abc123'
con = sc.connect(host='localhost', user='root', password=sqlpw, database='APR_Talkies', charset='utf8')
cur = con.cursor()

# Function to show a frame and hide the previous one
def Show(frame):
    global current
    if current != frame:
        current.pack_forget()
        frame.pack()
        current = frame

#Function to Commit    
def Commit():
    con.commit()

#Function to Rollback
def Rollback():
    con.rollback()

#Function to Close Program    
def Close():
    if messagebox.askokcancel("Exit", "Do you want to exit?"):
        if con.is_connected():
            Rollback()
            con.close()
            root.destroy()

# Function to go back to the main menu
def Main_menu():
    Show(main_menu)

#------------------------------------Admin-------------------------------------

# Function for the admin login
def Admin():
    global admin_uid, admin_pid, ad_error
    admin_frame = ttk.Frame(root)
    Show(admin_frame)

    userid = ttk.Label(admin_frame, text='Username')
    userid.grid(row=0, column=0, padx=10, pady=(100,5))

    admin_uid = ttk.Entry(admin_frame)
    admin_uid.grid(row=0, column=1, padx=10, pady=(100,5))

    pwd = ttk.Label(admin_frame, text='Password')
    pwd.grid(row=1, column=0, padx=10, pady=(5,10))

    admin_pid = ttk.Entry(admin_frame, show='*')
    admin_pid.grid(row=1, column=1, padx=10, pady=(5,10))

    lg = ttk.Button(admin_frame, text='LOGIN', command=Login_adm)
    lg.grid(row=2, column=0, padx=10, pady=(30,10), columnspan=2)

    bk = ttk.Button(admin_frame, text='Back', command=Main_menu)
    bk.grid(row=3, column=0, padx=10, pady=10, columnspan=2)
    
    ad_error = ttk.Label(admin_frame, text='', foreground='red')
    ad_error.grid(row=4, column=0, padx=10, pady=10, columnspan=2)

# Function to handle admin login
def Login_adm():
    u = admin_uid.get()
    p = admin_pid.get()
    if u == 'Admin' and p == '1234':
        Admin_menu()
    else:
        ad_error.config(text='Invalid username or password')

# Function for the admin menu
def Admin_menu():  
    admin_menu = ttk.Frame(root)
    Show(admin_menu)

    Label = ttk.Label(admin_menu, text='Choose what you would like to do?')
    Label.grid(row=0, column=0, padx=10, pady=(90,40))

    Add = ttk.Button(admin_menu, text='Add Movies', command= Add_movie)
    Add.grid(row=1, column=0, padx=10, pady=(20,8))
    
    Ed = ttk.Button(admin_menu, text='Edit', command= Edit_menu)
    Ed.grid(row=2, column=0, padx=10, pady=8)
    
    Vi = ttk.Button(admin_menu, text='View', command= View_menu)
    Vi.grid(row=3, column=0, padx=10, pady=8)
    
    de = ttk.Button(admin_menu, text='Delete', command= Delete)
    de.grid(row=4, column=0, padx=10, pady=8)
    
    bk1 = ttk.Button(admin_menu, text='Main Menu', command= Main_menu)
    bk1.grid(row=5, column=0, padx=10, pady=30)

# Function for Adding Movie
def Add_movie():
    global MovieId, m, l, d, g, a, f, r, sn, sho, n, e, rs
    add_frame = ttk.Frame(root)
    Show(add_frame)
    adj = ttk.Label(add_frame, text='Add Movie and its Details')
    adj.grid(row=0, column=0, padx=10, pady=(90,30), columnspan=4)
    MovieId=1
    
    redata='Select * from Movies'
    cur.execute(redata)
    data=cur.fetchall()
    
    if data:
        MovieId=data[-1][0]+1

    Mname = ttk.Label(add_frame, text='Movie Name')
    Mname.grid(row=1, column=0, padx=10, pady=(20,10))
    m = ttk.Entry(add_frame)
    m.grid(row=1, column=1, padx=(10,50), pady=(20,10))

    Lan = ttk.Label(add_frame, text='Language')
    Lan.grid(row=1, column=2, padx=10, pady=(20,10))
    l = ttk.Entry(add_frame)
    l.grid(row=1, column=3, padx=10, pady=(20,10))
    
    Dur = ttk.Label(add_frame, text='Duration')
    Dur.grid(row=2, column=0, padx=10, pady=10)
    d = ttk.Entry(add_frame)
    d.grid(row=2, column=1, padx=(10,50), pady=10)
    
    ge = ttk.Label(add_frame, text='Genre')
    ge.grid(row=2, column=2, padx=10, pady=10)
    g = ttk.Entry(add_frame)
    g.grid(row=2, column=3, padx=10, pady=10)
    
    ag = ttk.Label(add_frame, text='Age rating')
    ag.grid(row=3, column=0, padx=10, pady=10)
    a = ttk.Entry(add_frame)
    a.grid(row=3, column=1, padx=(10,50), pady=10)
    
    fo = ttk.Label(add_frame, text='Format')
    fo.grid(row=3, column=2, padx=10, pady=10)
    f = ttk.Entry(add_frame)
    f.grid(row=3, column=3, padx=10, pady=10)
    
    rel = ttk.Label(add_frame, text='Release Date')
    rel.grid(row=4, column=0, padx=10, pady=10)
    r = ttk.Entry(add_frame)
    r.grid(row=4, column=1, padx=(10,50), pady=10)
    
    Sc = ttk.Label(add_frame, text='Screen Number')
    Sc.grid(row=4, column=2, padx=10, pady=10)
    sn = ttk.Entry(add_frame)
    sn.grid(row=4, column=3, padx=10, pady=10)
    
    Sh = ttk.Label(add_frame, text='Show Time')
    Sh.grid(row=5, column=0, padx=10, pady=10)
    sho = ttk.Entry(add_frame)
    sho.grid(row=5, column=1, padx=(10,50), pady=10)
    
    Ns = ttk.Label(add_frame, text='Normal seat')
    Ns.grid(row=5, column=2, padx=10, pady=10)
    n = ttk.Entry(add_frame)
    n.grid(row=5, column=3, padx=10, pady=10)
    
    Ex = ttk.Label(add_frame, text='Executive Seat')
    Ex.grid(row=6, column=0, padx=10, pady=10)
    e = ttk.Entry(add_frame)
    e.grid(row=6, column=1, padx=(10,50), pady=10)
    
    Re = ttk.Label(add_frame, text='Recliner Seat')
    Re.grid(row=6, column=2, padx=10, pady=10)
    rs = ttk.Entry(add_frame)
    rs.grid(row=6, column=3, padx=10, pady=10)
    
    sub = ttk.Button(add_frame, text='Submit', command= Insert)
    sub.grid(row=7, column=0, padx=10, pady=(20,10), columnspan=4)
    
    bk = ttk.Button(add_frame, text='Back', command= Admin_menu)
    bk.grid(row=8, column=0, padx=10, pady=8, columnspan=4)

# Function for Saving Movie            
def Insert():
    Mdata=(MovieId, m.get(), l.get(), d.get(), g.get(), a.get(), f.get(), r.get(), sn.get(), sho.get(), n.get(), e.get(), rs.get())
    
    insert= "Insert into Movies values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"
    cur.execute(insert, Mdata)
    
    create= f'''CREATE TABLE {Mdata[1]}
        (ReservationId int,
         Date VARCHAR(20),
         Row int, Col int,
         Price int,
         PRIMARY KEY(Date, Row, Col))'''
    cur.execute(create)
    
    Commit()
    
    messagebox.showinfo("Success", "Movie details has been successfully inserted!")
    m.delete(0,tk.END)
    l.delete(0,tk.END)
    d.delete(0,tk.END)
    g.delete(0,tk.END)
    a.delete(0,tk.END)
    f.delete(0,tk.END)
    r.delete(0,tk.END)
    sn.delete(0,tk.END)
    sho.delete(0,tk.END)
    n.delete(0,tk.END)
    e.delete(0,tk.END)
    rs.delete(0,tk.END)

# Function to Edit Menu   
def Edit_menu():
    edit_menu = ttk.Frame(root)
    Show(edit_menu)
    lab = ttk.Label(edit_menu, text= 'For which movie would you like to change the show timings')
    lab.grid(row=0, column=0, padx=10, pady=(90,50))
    
    Sel= 'Select MovieName from Movies'
    cur.execute(Sel)
    movie=cur.fetchall()
    
    l= len(movie)
    j=1
    for i in range(l):
        b = ttk.Button(edit_menu, text=movie[i][0], command= lambda i=i: New_timing(movie[i][0]))
        b.grid(row=j, column=0, padx=10, pady=10)
        j=j+1
        
    bk = ttk.Button(edit_menu, text='Back', command= Admin_menu)
    bk.grid(row=j, column=0, padx=10, pady=8)

# Function for Editing time            
def New_timing(movie):
    global nti
    new_timing = ttk.Frame(root) 
    Show(new_timing)
    mna = ttk.Label(new_timing, text=movie)
    mna.grid(row=0, column=0, padx=10, pady=(90,20), columnspan=2)
    
    Sht= 'Select Show_Time from Movies where MovieName=%s'
    cur.execute(Sht,(movie,))
    showt= cur.fetchall()
    
    st = ttk.Label(new_timing, text='Current Show Time:')
    st.grid(row=1, column=0, padx=10, pady=10)
    sti = ttk.Label(new_timing, text=showt[0][0])
    sti.grid(row=1, column=1, padx=10, pady=10)
    
    nt = ttk.Label(new_timing, text='New Show Time:')
    nt.grid(row=2, column=0, padx=10, pady=10)
    nti = ttk.Entry(new_timing)
    nti.grid(row=2, column=1, padx=10, pady=10)
    
    ch = ttk.Button(new_timing, text='Change', command= lambda:Confirm_timing(movie))
    ch.grid(row=3, column=0, padx=10, pady=10, columnspan=2)
    
    bk = ttk.Button(new_timing, text='Back', command= Edit_menu)
    bk.grid(row=4, column=0, padx=10, pady=8, columnspan=2)
        
#Function to Confirm New show time
def Confirm_timing(movie):
    confirm_frame = ttk.Frame(root)
    Show(confirm_frame)
    new_time = nti.get()

    mna=ttk.Label(confirm_frame, text=movie)
    mna.grid(row=0, column=0, padx=10, pady=(90,20),columnspan=2)
    
    tst = ttk.Label(confirm_frame, text='The Show Time will be changed to:')
    tst.grid(row=1, column=0, padx=10, pady=10)
    ts = ttk.Label(confirm_frame, text=new_time)
    ts.grid(row=1, column=1, padx=10, pady=10)
    
    conf = ttk.Button(confirm_frame, text='Confirm', command= lambda:Success_timing(new_time,movie))
    conf.grid(row=2, column=0, padx=10, pady=(20,10), columnspan=2)
    
    bk = ttk.Button(confirm_frame, text='Back', command= lambda:New_timing(movie))
    bk.grid(row=3, column=0, padx=10, pady=10, columnspan=2)

#Function to Save New show time    
def Success_timing(new_time, movie):
    success_frame = ttk.Frame(root)
    Show(success_frame)
    
    up= 'UPDATE Movies SET Show_Time = %s WHERE MovieName = %s'
    cur.execute(up, (new_time, movie))
    Commit()
    
    suc = ttk.Label(success_frame, text= 'Timings have changed successfully!!')
    suc.grid(row=0, column=0, padx=10, pady=(90,20))
    
    adm = ttk.Button(success_frame, text='Admin Menu', command= Admin_menu)
    adm.grid(row=1, column=0, padx=10, pady=10)

#Function for Admin View Menu
def View_menu():
    view_menu = ttk.Frame(root)
    Show(view_menu)
    
    det = ttk.Label(view_menu, text='Which details would you like to view?')
    det.grid(row=0, column=0, padx=10, pady=(90,20))

    moviebut = ttk.Button(view_menu, text='Movies', command= Movie_view)
    moviebut.grid(row=1, column=0, padx=10, pady=(20,10))
    reservbut = ttk.Button(view_menu, text='Reservations', command= Reservation_admView)
    reservbut.grid(row=2, column=0, padx=10, pady=10)
    
    bk = ttk.Button(view_menu, text='Back', command= Admin_menu)
    bk.grid(row=3, column=0, padx=10, pady=(20,10))

#Function for Admin Movie View  
def Movie_view():
    movie_view = ttk.Frame(root)
    Show(movie_view)

    selec = ttk.Label(movie_view, text= 'Select a Movie to view its details')
    selec.grid(row=0, column=0, padx=10, pady=(90,20))
    
    Sel= 'Select MovieName from Movies'
    cur.execute(Sel)
    movie= cur.fetchall()
     
    l= len(movie)
    j=1
    for i in range(l):
        b = ttk.Button(movie_view, text=movie[i][0], command= lambda i=i: Movie_admDetails(movie[i][0]))
        b.grid(row=j, column=0, padx=10, pady=10)
        j= j+1
        
    bk = ttk.Button(movie_view, text='Back', command= View_menu)
    bk.grid(row=j, column=0, padx=10, pady=(20,10))

#Function to View the details of the selected movie Admin
def Movie_admDetails(movname):
    mov_details = ttk.Frame(root)
    Show(mov_details)
    
    fd= ("Calibri", 15,'bold')
    cd= '#FFFF99'
    bd= '#424242'
    
    select= 'SELECT * FROM Movies where MovieName=%s'
    cur.execute(select, (movname,))
    datmov= cur.fetchall()
     
    nm = ttk.Label(mov_details, text=movname)
    nm.grid(row=0, column=0, padx=10, pady=(90,40), columnspan=6)  
    
    mi = tk.Label(mov_details, text='MovieID:', font=fd, fg=cd, bg=bd)
    mi.grid(row=1, column=0, padx=10, pady=10, sticky='w')
    miv = ttk.Label(mov_details, text=datmov[0][0])
    miv.grid(row=1, column=1, padx=(10,50), pady=10)
    
    lan = tk.Label(mov_details, text='Language:', font=fd, fg=cd, bg=bd)
    lan.grid(row=1, column=2, padx=10, pady=10, sticky='w')
    ln = ttk.Label(mov_details, text=datmov[0][2])
    ln.grid(row=1, column=3, padx=(10,50), pady=10) 
    
    dur = tk.Label(mov_details, text='Duration:', font=fd, fg=cd, bg=bd)
    dur.grid(row=1, column=4, padx=10, pady=10, sticky='w')
    dr = ttk.Label(mov_details, text=datmov[0][3])
    dr.grid(row=1, column=5, padx=(10,50), pady=10)
    
    ge = tk.Label(mov_details, text='Genre:', font=fd, fg=cd, bg=bd)
    ge.grid(row=2, column=0, padx=10, pady=10, sticky='w')
    gr = ttk.Label(mov_details, text=datmov[0][4])
    gr.grid(row=2, column=1, padx=(10,50), pady=10)
    
    age = tk.Label(mov_details, text='Age rating:', font=fd, fg=cd, bg=bd)
    age.grid(row=2, column=2, padx=10, pady=10, sticky='w')
    ag = ttk.Label(mov_details, text=datmov[0][5])
    ag.grid(row=2, column=3, padx=(10,50), pady=10)
    
    fo = tk.Label(mov_details, text='Format:', font=fd, fg=cd, bg=bd)
    fo.grid(row=2, column=4, padx=10, pady=10, sticky='w')
    fm = ttk.Label(mov_details, text=datmov[0][6])
    fm.grid(row=2, column=5, padx=(10,50), pady=10)
    
    rel = tk.Label(mov_details, text='Release Date:', font=fd, fg=cd, bg=bd)
    rel.grid(row=3, column=0, padx=10, pady=10, sticky='w')
    rd = ttk.Label(mov_details, text=datmov[0][7])
    rd.grid(row=3, column=1, padx=(10,50), pady=10)  
    
    scrn = tk.Label(mov_details, text='Screen Number:', font=fd, fg=cd, bg=bd)
    scrn.grid(row=3, column=2, padx=10, pady=10, sticky='w')
    scrm = ttk.Label(mov_details, text=datmov[0][8])
    scrm.grid(row=3, column=3, padx=(10,50), pady=10)
   
    shti = tk.Label(mov_details, text='Show Time:', font=fd, fg=cd, bg=bd)
    shti.grid(row=3, column=4, padx=10, pady=10, sticky='w')
    shtim = ttk.Label(mov_details, text=datmov[0][9])
    shtim.grid(row=3, column=5, padx=(10,50), pady=10)
    
    nos = tk.Label(mov_details, text='Normal Seat:', font=fd, fg=cd, bg=bd)
    nos.grid(row=4, column=0, padx=10, pady=10, sticky='w')
    nose = ttk.Label(mov_details, text=datmov[0][10])
    nose.grid(row=4, column=1, padx=(10,50), pady=10)
    
    exs = tk.Label(mov_details, text='Executive Seat:', font=fd, fg=cd, bg=bd)
    exs.grid(row=4, column=2, padx=10, pady=10, sticky='w')
    exse = ttk.Label(mov_details, text=datmov[0][11])
    exse.grid(row=4, column=3, padx=(10,50), pady=10)
    
    rec = tk.Label(mov_details, text='Recliner Seat:', font=fd, fg=cd, bg=bd)
    rec.grid(row=4, column=4, padx=10, pady=10, sticky='w')
    recs = ttk.Label(mov_details, text=datmov[0][12])
    recs.grid(row=4, column=5, padx=(10,50),pady=10)
     
    adm = ttk.Button(mov_details, text='Admin Menu', command= Admin_menu)
    adm.grid(row=5, column=0, padx=10, pady=(30,10), columnspan=6)
    
    bk = ttk.Button(mov_details, text='Back', command= Movie_view)
    bk.grid(row=6, column=0, padx=10, pady=10, columnspan=6)
    
#Function to View APR Talkies Reservations Admin
def Reservation_admView():
    vr_frame = ttk.Frame(root)
    Show(vr_frame)
    vr_frame.pack(fill=tk.BOTH, expand=True)
    
    ser= 'Select * from Reservation'
    cur.execute(ser)
    red= cur.fetchall()

    data = [("Reservation Id", "Customer Name", "Movie Name", "Show Date","Show Time", "Seats", "Total Amount")]
    for m in red:
        data.append(m)

    reslabel = ttk.Label(vr_frame, text= 'Reservations of APR Talkies')
    reslabel.grid(row=0, column=0, padx=10, pady=(90,10),columnspan=2)

    canvas = tk.Canvas(vr_frame, width=1412, height=490, bg='#424242', highlightthickness=0)
    canvas.grid(row=1, column=0, padx=(62,0), pady=(20, 10))

    # Create a vertical scrollbar
    vsb = tk.Scrollbar(vr_frame, orient="vertical", command= canvas.yview)
    vsb.grid(row=0, column=1, padx=(45,0),sticky="sne", rowspan=5)
    canvas.configure(yscrollcommand=vsb.set)

    common_offset = 6
    Draw_table(canvas, data, common_offset)  

    canvas.update_idletasks()
    canvas.config(scrollregion=canvas.bbox("all"))

    adm = ttk.Button(vr_frame, text='Admin Menu', command= Admin_menu)
    adm.grid(row=2, column=0, padx=10, pady=(40,8), columnspan=2)

    bk = ttk.Button(vr_frame, text='Back', command= View_menu)
    bk.grid(row=3, column=0, padx=10, pady=8, columnspan=2)

    emp = ttk.Label(vr_frame, text='\n')
    emp.grid(row=4, column=0, padx=10, pady=8)
    
#Function to draw Reservation Table
def Draw_table(canvas, data, offset):
    row_height = 30
    num_rows = len(data)
    num_cols = len(data[0])
    col_width = [180 if i==3 else 470 if i==5 else 150 for i in range(num_cols)]
    fill_color = ['#FFFF99' if i==0 else 'white' for i in range(num_rows)]
    fonts = [("Calibri", 14,'bold') if i==0 else ("Calibri", 13) for i in range(num_rows)]
    
    # Draw all borders
    for i in range(num_rows + 1):
        y = i * row_height + offset
        canvas.create_line(offset, y, sum(col_width) + offset, y, fill="white", width=3)  # Horizontal lines

    for j in range(num_cols + 1):
        x = sum(col_width[:j]) + offset
        canvas.create_line(x, offset, x, row_height * num_rows + offset, fill="white", width=3)  # Vertical lines

    # Draw cells and content
    for i in range(len(data)):
        row = data[i]
        for j in range(len(row)):
            cell = row[j]
            x = sum(col_width[:j]) + col_width[j] / 2 + offset
            y = i * row_height + row_height / 2 + offset
            
            canvas.create_text(x, y, text=cell, anchor="center", font=fonts[i], fill=fill_color[i])

#Function to delete a movie
def Delete():
    delete_frame = ttk.Frame(root)
    Show(delete_frame)
    dele = ttk.Label(delete_frame, text='Which movie would you like to delete?')
    dele.grid(row=0, column=0, padx=10, pady=(90,50))
    
    select= 'Select MovieName from Movies'
    cur.execute(select)
    movi= cur.fetchall()
    
    l= len(movi)
    j=1
    for i in range(l):
        b = ttk.Button(delete_frame, text=movi[i][0], command= lambda i=i:Confirm_delete(movi[i][0]))
        b.grid(row=j, column=0, padx=10, pady=10)
        j=j+1
        
    bk = ttk.Button(delete_frame, text='Back', command= Admin_menu)
    bk.grid(row=j, column=0, padx=10, pady=8)
    Rollback()

#Function to Confirm the deletion
def Confirm_delete(movi):
    confdel_frame = ttk.Frame(root)
    Show(confdel_frame)
    
    mvdel = ttk.Label(confdel_frame, text= 'The following movie will be deleted from the database')
    mvdel.grid(row=0, column=0, padx=10, pady=(90,50))
    
    mvn = ttk.Label(confdel_frame, text=movi)
    mvn.grid(row=1, column=0, padx=10, pady=50)
    
    conf = ttk.Button(confdel_frame, text='Confirm', command= lambda:Success_delete(movi))
    conf.grid(row=2, column=0, padx=10, pady=50)
    
    bk = ttk.Button(confdel_frame, text='Back', command= Delete)
    bk.grid(row=3, column=0, padx=10, pady=10)

#Function to save the changes    
def Success_delete(movi):
    successdel = ttk.Frame(root)
    Show(successdel)
    
    delm = 'The '+movi+' has been deleted'
    delmv = ttk.Label(successdel, text=delm)
    delmv.grid(row=0, column=0, padx=10, pady=(90,50))
    
    delete= 'Delete from Movies where MovieName=%s'
    cur.execute(delete, (movi,))
    
    drop= f'Drop Table {movi}'
    cur.execute(drop)
    Commit()
    
    bk = ttk.Button(successdel, text='Admin Menu', command= Admin_menu)
    bk.grid(row=1, column=0, padx=10, pady=(0,10))

#------------------------------------------------------------------------------


#------------------------------------Client------------------------------------

# Function for the client login
def Client():
    global client_frame, client_uid, client_pw, lg_error
    client_frame = ttk.Frame(root)
    Show(client_frame)

    userid = ttk.Label(client_frame, text='Username')
    userid.grid(row=0, column=0, padx=10, pady=(100,5))

    client_uid = ttk.Entry(client_frame)
    client_uid.grid(row=0, column=1, padx=10, pady=(100, 5))

    pwd = ttk.Label(client_frame, text='Password')
    pwd.grid(row=1, column=0, padx=10, pady=(5,10))

    client_pw = ttk.Entry(client_frame, show='*')
    client_pw.grid(row=1, column=1, padx=10, pady=(5,10))

    lg = ttk.Button(client_frame, text='LOGIN', command= Login_cl)
    lg.grid(row=2, column=0, padx=10, pady=(30,10))
    
    sp=ttk.Button(client_frame, text='SIGNUP', command= Signup)
    sp.grid(row=2, column=1, padx=10, pady=(30,10))
    
    bk = ttk.Button(client_frame, text='Back', command= Main_menu)
    bk.grid(row=3, column=0, padx=10, pady=10, columnspan=2)
    
    lg_error = ttk.Label(client_frame, text='', foreground='red')
    lg_error.grid(row=4, column=0, padx=10, pady=10, columnspan=2)

# Function to handle client login
def Login_cl():
    global u
    u= client_uid.get()
    p=client_pw.get()
    c=0
    
    redata= 'Select * from Client'
    cur.execute(redata)
    data= cur.fetchall()
    

    for row in data:
        if row[1]==u and row[2]==p:
            c=1
            break   
    else:
        lg_error.config(text= 'Invalid Password or Username')
            
    if c==1:
        Client_menu()

# Function for the client signup
def Signup():
    global new_uid, new_pw, client_no, error_label
    signup_frame = ttk.Frame(root)
    Show(signup_frame)

    userid = ttk.Label(signup_frame, text='Username')
    userid.grid(row=0, column=0, padx=10, pady=(80,5))

    new_uid = ttk.Entry(signup_frame)
    new_uid.grid(row=0, column=1, padx=10, pady=(80,5))

    pwd = ttk.Label(signup_frame, text='Password')
    pwd.grid(row=1, column=0, padx=10, pady=5)

    new_pw = ttk.Entry(signup_frame, show='*')
    new_pw.grid(row=1, column=1, padx=10, pady=5)

    phone_no = ttk.Label(signup_frame, text='Phone Number')
    phone_no.grid(row=2, column=0, padx=10, pady=5)

    client_no = ttk.Entry(signup_frame)
    client_no.grid(row=2, column=1, padx=10, pady=5)
    
    sp = ttk.Button(signup_frame, text='SIGNUP', command= lambda:Signup_cl(signup_frame))
    sp.grid(row=3, column=0, padx=10, pady=(30,10), columnspan=2)
    
    bk = ttk.Button(signup_frame, text='Back', command= Main_menu)
    bk.grid(row=4, column=0, padx=10, pady=10, columnspan=2)
    
    error_label = ttk.Label(signup_frame, text='', foreground='red')
    error_label.grid(row=5, column=0, padx=10, pady=8, columnspan=2)

# Function to handle client signup
def Signup_cl(signup_frame):
    global u
    u= new_uid.get()
    p= new_pw.get()
    n= client_no.get()
    CuId=1
    c=0
    e=0
    redata= 'Select * from Client'
    cur.execute(redata)
    data= cur.fetchall()
    
    if data:
        CuId = data[-1][0] + 1

    for row in data:
        if row[1] == u:
            e = 1
            break

    if e == 0:
        # Check if the client number is 10 digits
        if len(n) == 10:
            # Username doesn't exist, insert new user into the database
            u_exists = any(row[1] == u for row in data)

            if not u_exists:
                insert = "INSERT INTO Client VALUES (%s, %s, %s, %s)"
                values = (CuId, u, p, n)
                cur.execute(insert, values)
                Commit()
                c=1

                new_uid.delete(0, 'end')
                new_pw.delete(0, 'end')
                client_no.delete(0, 'end')
        else:
            # Phone number is invalid
            error_label.config(text='Invalid Phone Number')
            client_no.delete(0, 'end')

    else:
        # Username already exists
        error_label.config(text='Username already exists!')
        new_uid.delete(0, 'end')
        new_pw.delete(0, 'end')
        client_no.delete(0, 'end')
        
    if c==1:
        Success_signup()

#Fuction for Successful signup    
def Success_signup():
    susp_frame = ttk.Frame(root)
    Show(susp_frame)

    las = ttk.Label(susp_frame, text='Signup Was Successful!!!')
    las.grid(row=0, column=0, padx=10, pady=(100,10))
    
    pr = ttk.Button(susp_frame, text='Continue', command=Client_menu)
    pr.grid(row=1, column=0, padx=10, pady=10)

# Function for the client menu
def Client_menu():
    client_menu = ttk.Frame(root)
    Show(client_menu)
    
    tx = 'Hello '+u+' What Would You Like To Do Today?'
    w = ttk.Label(client_menu, text=tx)
    w.grid(row=0, column=0, padx=10, pady=(90,50))
    
    reservation = ttk.Button(client_menu, text= 'Make a Reservation', command= Reservation_menu)
    reservation.grid(row=1, column=0, padx=10, pady=8)
    
    view = ttk.Button(client_menu, text= 'View Reservation', command=View_client_reservation)
    view.grid(row=2, column=0, padx=10, pady=8)
    
    cancel = ttk.Button(client_menu, text='Cancel Reservation', command=Cancel_menu)
    cancel.grid(row=3, column=0, padx=10, pady=8)
    
    bk1 = ttk.Button(client_menu, text='Main Menu', command= Main_menu)
    bk1.grid(row=4, column=0, padx=10, pady=30)
    Rollback()

# Function for the reservation menu
def Reservation_menu():
    reservation_menu = ttk.Frame(root)
    Show(reservation_menu)
    
    count= 'SELECT COUNT(*) FROM Movies'
    cur.execute(count)
    sh= cur.fetchall()
    nu= sh[0][0]
    n= str(nu)
    
    tx = 'Now Showing '+n+' Movies'
    now = ttk.Label(reservation_menu, text=tx)
    now.grid(row=0, column=0, padx=10, pady=(90,50))
    
    select= 'Select MovieName from Movies'
    cur.execute(select)
    movienm=cur.fetchall()
    
    l= len(movienm)
    j=1
    for i in range(l):
        b = ttk.Button(reservation_menu, text=movienm[i][0], command= lambda i=i: Movie_details(movienm[i][0]))
        b.grid(row=j, column=0, padx=10, pady=10)
        j=j+1
        
    bk = ttk.Button(reservation_menu, text='Back', command= Client_menu)
    bk.grid(row=j, column=0, padx=10, pady=8)
    
#Function for Movie Details for client
def Movie_details(moviename):
    global movie, detmv
    movie_details = ttk.Frame(root)
    Show(movie_details)

    fd= ("Calibri", 15,'bold')
    cd= '#FFFF99'
    bd= '#424242'

    select= 'SELECT * FROM Movies where MovieName=%s'
    cur.execute(select, (moviename,))
    detmv = cur.fetchall()
    movie = detmv[0][1]
    
    nm = ttk.Label(movie_details, text=movie)
    nm.grid(row=0, column=0, padx=10, pady=(90,30),columnspan=4)  
    
    fo = tk.Label(movie_details, text='Format:', font=fd, fg=cd, bg=bd)
    fo.grid(row=1, column=0, padx=10, pady=10, sticky='w')
    fm = ttk.Label(movie_details, text= detmv[0][6])
    fm.grid(row=1, column=1, padx=(10,60), pady=10)
    
    lan = tk.Label(movie_details, text='Language:', font=fd, fg=cd, bg=bd)
    lan.grid(row=1, column=2, padx=10, pady=10, sticky='w')
    ln = ttk.Label(movie_details, text= detmv[0][2])
    ln.grid(row=1, column=3, padx=10, pady=10)  
    
    dur = tk.Label(movie_details, text='Duration:', font=fd, fg=cd, bg=bd)
    dur.grid(row=2, column=0, padx=10, pady=10, sticky='w')
    dr = ttk.Label(movie_details, text= detmv[0][3])
    dr.grid(row=2, column=1, padx=(10,60), pady=10)
    
    age = tk.Label(movie_details, text='Age rating:', font=fd, fg=cd, bg=bd)
    age.grid(row=2, column=2, padx=10, pady=10, sticky='w')
    ag = ttk.Label(movie_details, text= detmv[0][5])
    ag.grid(row=2, column=3, padx=10, pady=10)
    
    ge = tk.Label(movie_details, text='Genre:', font=fd, fg=cd, bg=bd)
    ge.grid(row=3, column=0, padx=10, pady=10, columnspan=2, sticky='we')
    gr = ttk.Label(movie_details, text= detmv[0][4])
    gr.grid(row=3, column=2, padx=10, pady=10, columnspan=2, sticky='we')
    
    rel = tk.Label(movie_details, text='Release Date:', font=fd, fg=cd, bg=bd)
    rel.grid(row=4, column=0, padx=10, pady=10, columnspan=2, sticky='we')
    rd = ttk.Label(movie_details, text= detmv[0][7])
    rd.grid(row=4, column=2, padx=10, pady=10, columnspan=2, sticky='we')  

    book = ttk.Button(movie_details, text='Book Tickets', command= Date)
    book.grid(row=5, column=0, padx=10, pady=(30, 10), columnspan=4)  

    bk = ttk.Button(movie_details, text='Back', command= Reservation_menu)
    bk.grid(row=6, column=0, padx=10, pady=10, columnspan=4)

#Function for date and seats selection
def Date():
    date_frame = ttk.Frame(root)
    Show(date_frame)
    
    fd= ("Calibri", 15,'bold')
    cd= '#FFFF99'
    bd= '#424242'
    
    nm = ttk.Label(date_frame, text=movie)
    nm.grid(row=0, column=0, padx=10, pady=(90,20),columnspan=2)
    
    t = tk.Label(date_frame, text='Show Time:', font=fd, fg=cd, bg=bd)
    t.grid(row=1, column=0, padx=10, pady=10)
    
    tm = ttk.Label(date_frame, text= detmv[0][9])
    tm.grid(row=1, column=1, padx=10, pady=10)
    
    d = tk.Label(date_frame, text='Select a Date', font=fd, fg=cd, bg=bd)
    d.grid(row=2, column=0, padx=10, pady=10)

    avd = ['1 February 2024', '2 February 2024', '3 February 2024', '4 February 2024']
    date = ttk.Combobox(date_frame, state="readonly")
    date.set(avd[0])
    date.grid(row=2, column=1, padx=10, pady=10)
    date['values'] = avd
    
    h = tk.Label(date_frame, text='How many Seats?', font=fd, fg=cd, bg=bd)
    h.grid(row=3, column=0, padx=10, pady=10)
    no=[]
    for i in range(1,11):
        no.append(i)
    nseats = ttk.Combobox(date_frame, state="readonly")
    nseats.set(no[0])
    nseats.grid(row=3, column=1, padx=10, pady=10)
    nseats['values'] = no
    
    #pricing
    p = ttk.Label(date_frame, text='Seat Prices')
    p.grid(row=4, column=0, padx=10, pady=(30,10), columnspan=2)
    
    ns = tk.Label(date_frame, text='Normal Seat:', font=fd, fg=cd, bg=bd)
    ns.grid(row=5, column=0, padx=10, pady=10)
    np = ttk.Label(date_frame, text= detmv[0][10])
    np.grid(row=5, column=1, padx=10, pady=10)
    
    es = tk.Label(date_frame, text='Executive Seat:', font=fd, fg=cd, bg=bd)
    es.grid(row=6, column=0, padx=10, pady=10)
    ep = ttk.Label(date_frame, text= detmv[0][11])
    ep.grid(row=6, column=1, padx=10, pady=10)
    
    res = tk.Label(date_frame, text='Recliner Seat:', font=fd, fg=cd, bg=bd)
    res.grid(row=7, column=0, padx=10, pady=10)
    rp = ttk.Label(date_frame, text= detmv[0][12])
    rp.grid(row=7, column=1, padx=10, pady=10)
    
    ss = ttk.Button(date_frame, text='Select Seats', command= lambda:Seats(date,nseats))
    ss.grid(row=8, column=0, padx=10, pady=(30,10), columnspan=2)
    
    bk = ttk.Button(date_frame, text='Back', command= lambda:Movie_details(movie))
    bk.grid(row=9, column=0, padx=10, pady=10, columnspan=2)

#Function for seats arrangement
def Seats(date, nseats):
    global sdate, nseat, buttons, rseat, cseat
    seat_frame = ttk.Frame(root)
    Show(seat_frame)
    seat_frame.pack(fill=tk.BOTH, expand=True)
    
    sdate = date.get()
    nseat = int(nseats.get())

    color_frame = ttk.Frame(seat_frame)
    color_frame.pack(side='left')
    
    sys = tk.Button(color_frame, text='     ', state= "disabled")
    sys.grid(row=0, column=0, padx=(145,10), pady=5)
    sysl = ttk.Label(color_frame, text='Available')
    sysl.grid(row=0, column=1, padx=(10,116), pady=5)
    
    gr = tk.Button(color_frame, text='     ', bg='green', state= "disabled")
    gr.grid(row=1, column=0, padx=(145,10), pady=5)
    grl = ttk.Label(color_frame, text='Selected')
    grl.grid(row=1, column=1, padx=(10,116), pady=5)
    
    rd = tk.Button(color_frame, text='     ', bg='red', state="disabled")
    rd.grid(row=2, column=0, padx=(145,10), pady=5)
    rdl = ttk.Label(color_frame, text='Booked')
    rdl.grid(row=2, column=1, padx=(10,116), pady=5)
    
    central_frame = ttk.Frame(seat_frame)
    central_frame.pack(side='left', anchor='e')
    
    nm = ttk.Label(central_frame, text=movie)
    nm.grid(row=0, column=0, padx=10, pady=(30,3),columnspan=12)
    
    d = ttk.Label(central_frame, text=sdate)
    d.grid(row=1, column=0, padx=10, pady=(4,5), sticky='w')
    
    tm = ttk.Label(central_frame, text= detmv[0][9])
    tm.grid(row=1, column=11, padx=(10,0), pady=(4,5), sticky='e')
    
    sct = tk.Label(central_frame, text='All Eyes This Way Please!', bg='light sky blue', font=df_font, width=30)
    sct.grid(row=2, column=0, padx=10, pady=0, columnspan=12, sticky='s')
    
    button_frame = ttk.Frame(central_frame)
    button_frame.grid(row=3, column=0, padx=10, pady=10, columnspan=12)
    
    sp= 'SELECT Normal_seat, Executive_Seat, Recliner_Seat FROM movies WHERE MovieName=%s'
    cur.execute(sp,(movie,))
    seatpricing= cur.fetchall()

    rows = 11
    cols = 10

    buttons= {}
    buttons[sdate]= []
    selected= []
    rseat= []
    cseat= []

    for i in range(rows):
        r_buttons= []
        seat_type = ''
        row_letter = Letter(i)
        row_label = ttk.Label(button_frame, text=row_letter)
        row_label.grid(row=i, column=0, padx=3, pady=4, sticky='w')
        if i < 3:
            seat_type = 'Normal'
            price= seatpricing[0][0]
        elif i >= 3 and i <= 9:
            seat_type = 'Executive'
            price= seatpricing[0][1]
        elif i == 10:
            seat_type = 'Recliner'
            price= seatpricing[0][2]
        
        if seat_type:
            label_text = f'{seat_type} Seat'
            label = tk.Label(button_frame, text=label_text, bg='white', font=df_font, width= 14)
            label.grid(row=i, column=cols+1, padx=(8,0), pady=4, sticky='w')
        
        for j in range(cols):
            tx= f'{row_letter}-{j+1}'
            b=tk.Button(button_frame, text=tx, font=df_font, width=4, command= lambda i=i, j=j, sdate=sdate, price=price:Select_seat(i, j, price, selected))
            b.grid(row=i, column=j+1, padx=10, pady=6)
            r_buttons.append(b)
            if i==10:
                col_label = ttk.Label(button_frame, text=j+1)
                col_label.grid(row=i+1, column=j+1, padx=3, pady=0, sticky='n')
        buttons[sdate].append(r_buttons)
        
    book = ttk.Button(central_frame, text='Book', command= lambda:Selected(selected))
    book.grid(row=4, column=0, padx=10, pady=(0,6), columnspan=12)
    cancel = ttk.Button(central_frame, text='Cancel', command= Client_menu)
    cancel.grid(row=5, column=0, padx=10, pady=6, columnspan=12)
    
    Load_seat()

#Function for Letter Label
def Letter(row_index):
    return chr(ord('A') + row_index)

#Function When seat is selected
def Select_seat(i, j, price, selected):
    global ReservationId
    
    redata= 'Select * from Reservation'
    cur.execute(redata)
    data= cur.fetchall()
    ReservationId=1
    
    if data:
        ReservationId= data[-1][0]+1
    
    jl= str(j+1)
    
    if len(selected)<nseat or (i in rseat and j in cseat) :
        if buttons[sdate][i][j]['bg']=='green' :
            buttons[sdate][i][j].config(bg='SystemButtonFace', fg='black')
            delete= f'DELETE FROM {movie} WHERE Date=%s AND row=%s AND col=%s'
            values= (sdate, i, j)
            cur.execute(delete, values)
            selected.remove([Letter(i)+'-'+jl, price])
            rseat.remove(i)
            cseat.remove(j)
        else:
            buttons[sdate][i][j].config(bg='green', fg='white')
            ins=f'INSERT INTO {movie} VALUES (%s,%s,%s,%s,%s)'
            values=(ReservationId, sdate, i, j, price)
            cur.execute(ins, values)
            selected.append([Letter(i)+'-'+jl, price])
            rseat.append(i)
            cseat.append(j)
            
    else:
        mg= f'You have already selected {nseat} seats'
        messagebox.showinfo('Message', mg)
        
#Command for book button of Seats Function
def Selected(selected):
    if selected:
        Bill(selected)
    else:
        messagebox.showinfo('Message','You have not selected any seats')

#Function to load booked seats
def Load_seat():
    select= f'SELECT row, col FROM {movie} WHERE Date=%s'
    cur.execute(select,(sdate,))
    booked= cur.fetchall()
    for row, col in booked:
        buttons[sdate][row][col].config(state='disabled', bg='red')

#Function for bill        
def Bill(selected):    
    bill_frame=ttk.Frame(root)
    Show(bill_frame)
    
    select= 'Select Phoneno from Client where Name=%s'
    cur.execute(select,(u,))
    cl= cur.fetchall()
    
    time= detmv[0][9]
    
    seat_info=''
    total_price=0
    for i in selected:
        seat_info=seat_info+i[0]+', '
        total_price=total_price+i[1]
        
    seat_info = seat_info.rstrip(', ')    
    
    nm = ttk.Label(bill_frame, text=movie)
    nm.grid(row=0, column=0, padx=10, pady=(90,8), sticky='w')
    
    nt= len(selected)    
    numt=ttk.Label(bill_frame, text=nt)
    numt.grid(row=0, column=1, padx=(60,0), pady=(80,8), sticky='e')
    
    lnfm = detmv[0][2]+', '+detmv[0][6]
    lnfml = ttk.Label(bill_frame, text=lnfm)
    lnfml.grid(row=1, column=0, padx=10, pady=8, sticky='w')
    
    ti = ttk.Label(bill_frame, text='tickets')
    ti.grid(row=1, column=1, padx=(60,0), pady=8, sticky='e')

    dm=sdate+' | '+time
    dt = ttk.Label(bill_frame, text=dm)
    dt.grid(row=2, column=0, padx=10, pady=8, sticky='w')
    
    sf = ttk.Label(bill_frame, text=seat_info)
    sf.grid(row=2, column=1, padx=(60,0), pady=8, sticky='e')
    
    srn= str(detmv[0][8])
    ap='APR Talkies (Screen '+srn+')'
    apr = ttk.Label(bill_frame, text=ap)
    apr.grid(row=3, column=0, padx=10, pady=8, sticky='w')

    tp = ttk.Label(bill_frame, text='Tickets Price')
    tp.grid(row=4, column=0, padx=10, pady=(40,30), sticky='w')
    
    p = ttk.Label(bill_frame, text=total_price)
    p.grid(row=4, column=1, padx=(60,0), pady=(40,30), sticky='e')
    
    us = ttk.Label(bill_frame, text=u)
    us.grid(row=5, column=0, padx=10, pady=(25,8), columnspan=2)
    
    cont = ttk.Label(bill_frame, text=cl[0][0])
    cont.grid(row=6, column=0, padx=10, pady=8, columnspan=2)
    
    pl = ttk.Label(bill_frame, text='Please Do The Payment At Ticket Counter')
    pl.grid(row=7, column=0, padx=10, pady=(8,15), columnspan=2)

    book = ttk.Button(bill_frame, text='Book', command= Success_book)
    book.grid(row=8, column=0, padx=10, pady=(20,10), columnspan=2)    
    
    cancel = ttk.Button(bill_frame, text='Cancel', command= Client_menu)
    cancel.grid(row=9, column=0, padx=10, pady=10, columnspan=2)
       
    insert= "Insert into Reservation values(%s,%s,%s,%s,%s,%s,%s)"
    values= (ReservationId, u, movie, sdate, time, seat_info, total_price)
    cur.execute(insert, values) 

#Function for Successful Booking    
def Success_book():
    booked_frame = ttk.Frame(root)
    Show(booked_frame)
    
    scs = ttk.Label(booked_frame, text= 'Your Seats Have Been Successfully Reserved')
    scs.grid(row=0, column=0, padx=10, pady=(130,10))
    
    cte = ttk.Button(booked_frame, text='Continue', command= Client_menu)
    cte.grid(row=1, column=0, padx=10, pady=30)
    Commit()

#Function to View Reservations Client
def View_client_reservation():   
    reservations_frame = ttk.Frame(root)
    Show(reservations_frame)
    reservations_frame.pack(fill=tk.BOTH, expand=True)
    
    sel= "Select * from Reservation where Name=%s"
    cur.execute(sel,(u,))
    reservations= cur.fetchall()
    
    label = ttk.Label(reservations_frame, text= 'Your Current Reservations')
    label.grid(row=0, column=0, padx=10, pady=(90,10),columnspan=2)
    
    canvas = tk.Canvas(reservations_frame, width=182, height=530, bg='#424242', highlightthickness=0)
    canvas.grid(row=1, column=0, padx=(676,0), pady=(20, 10))
    
    vsb = tk.Scrollbar(reservations_frame, orient="vertical", command=canvas.yview)
    vsb.grid(row=0, column=1, padx=(661,0), sticky="sne", rowspan=4)
    canvas.configure(yscrollcommand=vsb.set)
    
    button_frame = ttk.Frame(canvas)
    canvas.create_window((0, 0), window=button_frame, anchor="nw")
    
    button_width = 18
    button_height = 8
    r=0
      
    for tuples in reservations:
        button_text = f'''{tuples[2]}\n\n{tuples[3]}\n{tuples[4]}\n\nReservation ID: {tuples[0]}'''
        
        
        reservation_button = tk.Button(button_frame, text=button_text,
                                       font=res_font,
                                       width=button_width,
                                       height=button_height,
                                       command=lambda i=tuples: View_details(i))
        
        reservation_button.grid(row=r, column=0, padx=5, pady=8)
        r=r+1
    
    button_frame.update_idletasks()
    canvas.config(scrollregion=canvas.bbox("all"))
    
    b1 = ttk.Button(reservations_frame, text='Back', command= Client_menu)
    b1.grid(row=2, column=0, padx=10, pady=(30,10), columnspan=2)
    
    emp = ttk.Label(reservations_frame, text='\n')
    emp.grid(row=3, column=0, padx=10, pady=14)

#Function to View Details of a Reservation Client
def View_details(i):
    fd= ("Calibri", 15,'bold')
    cd= '#FFFF99'
    bd= '#424242'
    
    mainvd_frame=ttk.Frame(root)
    Show(mainvd_frame)
    
    view_detailsframebox = tk.Frame(mainvd_frame, highlightbackground=cd, highlightthickness=3, bg=bd)
    view_detailsframebox.pack(pady=(70,0))
    
    view_detailsframe = ttk.Frame(view_detailsframebox)
    view_detailsframe.pack(padx=(5,0))
    
    bv_frame=ttk.Frame(mainvd_frame)
    bv_frame.pack(pady=20)

    rmname=i[2]

    sel= 'Select * from Movies where MovieName=%s'
    cur.execute(sel,(rmname,))
    rmdet=cur.fetchall()
    
    nm = ttk.Label(view_detailsframe, text=rmname)
    nm.grid(row=0, column=0, padx=10, pady=20, columnspan=2)
    
    lnfm = rmdet[0][5]+' | '+rmdet[0][2]+' | '+rmdet[0][6]
    lnfml = ttk.Label(view_detailsframe, text=lnfm)
    lnfml.grid(row=1, column=0, padx=10, pady=0, sticky='w')
    
    ti = ttk.Label(view_detailsframe, text='APR Talkies')
    ti.grid(row=2, column=0, padx=10, pady=(0,10), sticky='w')
    
    dt = tk.Label(view_detailsframe, text='Date:', font=fd, fg=cd, bg=bd)
    dt.grid(row=3, column=0, padx=10, pady=10, sticky='w')
    rdate=ttk.Label(view_detailsframe, text=i[3])
    rdate.grid(row=3, column=1, padx=(0,15), pady=10, sticky='w')
    
    shotime = tk.Label(view_detailsframe,text='Time:', font=fd, fg=cd, bg=bd)
    shotime.grid(row=4, column=0, padx=10, pady=10, sticky='w')
    time = ttk.Label(view_detailsframe, text=i[4])
    time.grid(row=4, column=1, padx=10, pady=10)
    
    sf = tk.Label(view_detailsframe, text='Seats Info', font=fd, fg=cd, bg=bd)
    sf.grid(row=5, column=0, padx=10, pady=(10,0), sticky='w')
    
    srn= str(rmdet[0][8])
    ap='Screen '+srn
    apr = ttk.Label(view_detailsframe, text=ap)
    apr.grid(row=6, column=0, padx=10, pady=0, sticky='w')

    sno=ttk.Label(view_detailsframe, text=i[5])
    sno.grid(row=7, column=0, padx=10, pady=(0,10),sticky='w')
    
    tot=tk.Label(view_detailsframe, text='Total:', font=fd, fg=cd, bg=bd)
    tot.grid(row=8, column=0, padx=10, pady=10, sticky='w')
    totpr = ttk.Label(view_detailsframe, text=i[6])
    totpr.grid(row=8, column=1, padx=0, pady=10, sticky='w')
    
    res_id = tk.Label(view_detailsframe, text= 'Reservation ID:', font=fd, fg=cd, bg=bd)
    res_id.grid(row=9, column=0, padx=(10,0), pady=10, sticky='w')
    resv = ttk.Label(view_detailsframe, text=i[0])
    resv.grid(row=9, column=1, padx=0, pady=10, sticky='w')

    cont = ttk.Button(bv_frame, text='Continue', command= Client_menu)
    cont.grid(row=0, column=0, padx=10, pady=(20,10))
    
    bk = ttk.Button(bv_frame, text='Back',command= View_client_reservation)
    bk.grid(row=1, column=0, padx=10, pady=10)
       
#Function to Cancel Client's Reservation
def Cancel_menu():   
    cancel_frame = ttk.Frame(root)
    Show(cancel_frame)
    cancel_frame.pack(fill=tk.BOTH, expand=True)
     
    sel= "Select * from Reservation where Name=%s"
    cur.execute(sel,(u,))
    reservations=cur.fetchall()
    
    label = ttk.Label(cancel_frame, text= 'Your Current Reservations')
    label.grid(row=0, column=0, padx=10, pady=(90, 10), columnspan=2)
    
    canvas = tk.Canvas(cancel_frame, width=182, height=530, bg='#424242', highlightthickness=0)
    canvas.grid(row=1, column=0, padx=(676,0), pady=(20, 10))
    
    vsb = tk.Scrollbar(cancel_frame, orient="vertical", command=canvas.yview)
    vsb.grid(row=0, column=1, padx=(661,0), sticky="sne", rowspan=4)
    canvas.configure(yscrollcommand=vsb.set)
    
    button_frame = ttk.Frame(canvas)
    canvas.create_window((0, 0), window=button_frame, anchor="nw")
    
    button_width = 18  
    button_height = 8  
    r=0
      
    for tuples in reservations:
        button_text = f'''{tuples[2]}\n\n{tuples[3]}\n{tuples[4]}\n\nReservation ID: {tuples[0]}'''
        
        
        reservation_button = tk.Button(button_frame, text=button_text,
                                       font=res_font,
                                       width=button_width,
                                       height=button_height,
                                       command=lambda z=tuples: Cancel_details(z))
        
        reservation_button.grid(row=r, column=0, padx=5, pady=8)
        r=r+1
    
    button_frame.update_idletasks()
    canvas.config(scrollregion=canvas.bbox("all"))
    
    b1 = ttk.Button(cancel_frame,text='Back', command= Client_menu)
    b1.grid(row=2, column=0, padx=10, pady=(30,10), columnspan=2)
    emp = ttk.Label(cancel_frame,text='\n')
    emp.grid(row=3, column=0, padx=10, pady=14)
 
#Function to Confirm Cancellation of a Reservation Client
def Cancel_details(z):
    fd= ("Calibri", 15,'bold')
    cd= '#FFFF99'
    bd= '#424242'
    
    maincd_frame = ttk.Frame(root)
    Show(maincd_frame)
    
    cancel_detailframebox = tk.Frame(maincd_frame, highlightbackground=cd, highlightthickness=3, bg=bd)
    cancel_detailframebox.pack(pady=(70,0))
    
    cancel_detailframe=ttk.Frame(cancel_detailframebox)
    cancel_detailframe.pack(padx=(5,0))
    
    bc_frame=ttk.Frame(maincd_frame)
    bc_frame.pack(pady=20)
    
    movni=z[2]
    rid=z[0]

    sel= 'Select * from Movies where MovieName=%s'
    cur.execute(sel,(movni,))
    rmdet=cur.fetchall()
    
    nm = ttk.Label(cancel_detailframe, text=movni)
    nm.grid(row=0, column=0, padx=10, pady=20, columnspan=2)
    
    lnfm = rmdet[0][5]+' | '+rmdet[0][2]+' | '+rmdet[0][6]
    lnfml = ttk.Label(cancel_detailframe, text=lnfm)
    lnfml.grid(row=1, column=0, padx=10, pady=0, sticky='w')
    
    ti = ttk.Label(cancel_detailframe, text='APR Talkies')
    ti.grid(row=2, column=0, padx=10, pady=(0,10), sticky='w')

    dt = tk.Label(cancel_detailframe, text='Date:', font=fd, fg=cd, bg=bd)
    dt.grid(row=3, column=0, padx=10, pady=10, sticky='w')
    rdate = ttk.Label(cancel_detailframe, text=z[3])
    rdate.grid(row=3, column=1, padx=(0,15), pady=10, sticky='w')
    
    shotime = tk.Label(cancel_detailframe,text='Time:', font=fd, fg=cd, bg=bd)
    shotime.grid(row=4, column=0, padx=10, pady=10, sticky='w')
    time=ttk.Label(cancel_detailframe, text=z[4])
    time.grid(row=4, column=1, padx=10, pady=10)
    
    sf = tk.Label(cancel_detailframe, text='Seats Info', font=fd, fg=cd, bg=bd)
    sf.grid(row=5, column=0, padx=10, pady=(10,0), sticky='w')
    
    srn= str(rmdet[0][8])
    ap='Screen '+srn
    apr = ttk.Label(cancel_detailframe, text=ap)
    apr.grid(row=6, column=0, padx=10, pady=0, sticky='w')

    sno = ttk.Label(cancel_detailframe, text=z[5])
    sno.grid(row=7, column=0, padx=10, pady=(0,10),sticky='w')
    
    tot = tk.Label(cancel_detailframe, text='Total:', font=fd, fg=cd, bg=bd)
    tot.grid(row=8, column=0, padx=10, pady=10, sticky='w')
    totpr = ttk.Label(cancel_detailframe, text=z[6])
    totpr.grid(row=8, column=1, padx=0, pady=10, sticky='w')
    
    res_id = tk.Label(cancel_detailframe, text= 'Reservation ID:', font=fd, fg=cd, bg=bd)
    res_id.grid(row=9, column=0, padx=(10,0), pady=10, sticky='w')
    resv = ttk.Label(cancel_detailframe, text=z[0])
    resv.grid(row=9, column=1, padx=0, pady=10, sticky='w')

    canconf = ttk.Label(bc_frame, text='Would you like to proceed with the cancellation?')
    canconf.grid(row=0, column=0, padx=10, pady=(20,10))
    
    conf = ttk.Button(bc_frame, text='Confirm', command= lambda:Success_cancel(movni, rid))
    conf.grid(row=1, column=0, padx=10, pady=10)
    
    bk = ttk.Button(bc_frame, text='Back',command= Cancel_menu)
    bk.grid(row=2, column=0, padx=10, pady=10)

#Function to Execute the Cancellation of a Reservation Client
def Success_cancel(movni,rid):
    success_cancel = ttk.Frame(root)
    Show(success_cancel)
    
    canresv = ttk.Label(success_cancel, text= 'Your Reservation has been cancelled')
    canresv.grid(row=0, column=0, padx=10, pady=(90,10))
    
    delete1= f'Delete from {movni} where ReservationId=%s'
    cur.execute(delete1,(rid,))
    
    delete2='Delete from Reservation where ReservationId=%s'
    cur.execute(delete2,(rid,))
    Commit()
    
    bk=ttk.Button(success_cancel, text='Continue', command= Client_menu)
    bk.grid(row=1, column=0, padx=10, pady=10)

#------------------------------------------------------------------------------

# Main program
root = tk.Tk()
root.configure(bg='#424242')
root.title("APR Talkies")

w = root.winfo_screenwidth()
h = root.winfo_screenheight()
root.geometry("%dx%d" % (w, h))
root.wm_state('zoomed')

style = ThemedStyle(root)
style.set_theme("black")

h_font=("Bookman Old Style bold", 60)
wel_font = ("Times New Roman", 22)
t_font=("Times New Roman", 18)
w_font=("Century", 16)
new_font = ("Canva Sans", 16)
res_font = ("Canva Sans", 12)
df_font= ("Segoe UI", 11, "normal")

style.configure(".", font=new_font)
style.configure("TFrame", bg='#424242')
style.configure("TButton", anchor="center")

# Main menu frame
main_menu = ttk.Frame(root)
main_menu.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)  

heading = tk.Label(main_menu, text='APR TALKIES', font=h_font, fg='#FFFF00', bg='#424242')
heading.pack(pady=(30, 40)) 

wel = tk.Label(main_menu, text='Welcome to APR TALKIES', font=wel_font, fg='#A3FF00', bg='#424242')
wel.pack(pady=(30, 0)) 

tag = tk.Label(main_menu, text='Where Every Seat is a Front-Row Experience!', font=t_font, fg='#FFFF99', bg='#424242')
tag.pack(pady=(0, 30)) 

who = tk.Label(main_menu, text='Who is trying to login?', font=w_font, fg='white', bg='#424242')
who.pack(pady=20)

adm = ttk.Button(main_menu, text='ADMIN', command= Admin)
adm.pack(pady=(0, 10), ipadx=20, ipady=4)

cl = ttk.Button(main_menu, text='CUSTOMER', command= Client)
cl.pack(pady=(0, 10), ipadx=10, ipady=4)

current = main_menu
root.protocol("WM_DELETE_WINDOW", Close)

root.mainloop()