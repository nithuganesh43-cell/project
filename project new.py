"""
========================================================================================================
                                                                                                                                                                                                                                                                                                                  P R O D U C T   D E T A I L S
                                                                                      P Y T H O N
                                                                                   Tkinter System
***Username : nithu
***Password : 184
========================================================================================================
"""
from tkinter import*
from tkinter import messagebox
from tkinter import filedialog
from tkinter import ttk
import random 
import smtplib
import sqlite3
a=Tk()
#===================Show or Hide Password======================
def show():
    if(e2.cget("show")=="*"):
        e2.config(show="")
        b3.config(text="HIDE")
    else:
        e2.config(show="*")
        b3.config(text="SHOW")
def clr():
    e1.delete(0,END)
    e2.delete(0,END)
s=str(random.randint(1000,9999))
def register():
    b=Tk()
    def clear():
           e3.delete(0,END)
           e4.delete(0,END)
           e5.delete(0,END)
           e6.delete(0,END)
#=======================OTP Verification=========================
    def verify():
           if(s==e6.get() and e4.get()==e5.get()):
              messagebox.showinfo("Verification","OTP Verified Successfully")
           else:
               messagebox.showinfo("error","incorrect OTP or wrong password")
#====Save Email ID,Password,Confirm Password and OTP in database====
    def save():
            con=sqlite3.connect('elamathi.db')
            cur=con.cursor()
            qur="create table if not exists t1(EMAILID varchar(50),Password varchar(50),ConfirmPassword varchar(50),OTP int)"
            cur.execute(qur)
            x=e3.get()
            x1=e4.get()
            x2=e5.get()
            x3=e6.get()
            datas=(x,x1,x2,x3)
            qur1="insert into t1(EMAILID,Password,ConfirmPassword,OTP)values(?,?,?,?)"
            cur.execute(qur1,datas)
            con.commit()
            d='select*from t1'
            cur.execute(d)
            f=cur.fetchall()
            messagebox.showinfo("DATABASE RECORDS",str(f))
#==========================OTP Sending==========================
    def OTP():
            email=e3.get()
            sender_email="nithudharani3@gmail.com"
            sender_password="vmwm iaip lilc bugr"
            rec_email=e3.get()
            server=smtplib.SMTP("smtp.gmail.com",587)
            server.starttls()
            server.login(sender_email,sender_password)
            msg="your otp is{}".format(s)
            server.sendmail(sender_email,rec_email,msg)
            server.quit()
            get_otp=e6.get()
            
    b.title("LOGIN PAGE")
    b.geometry("500x500")
    b.config(bg="#4A1942")
    l3=Label(b,text="REGISTER PAGE",width=20,bg="#4A1942",fg="#FFE8B6",font=("seige UI",20))
    l3.pack()
    g=Frame(b,bd=5,bg="#6D214F",width=480,height=350)
    g.place(x=10,y=100)
    l4=Label(g,text="EMAILID",width=15,bg="#6D214F",fg="#FFE8B6",font=("courier new",15))
    l4.place(x=40,y=20)
    e3=Entry(g,font=("calibri",15))
    e3.place(x=260,y=20)
    l5=Label(g,text="Password",width=15,bg="#6D214F",fg="#FFE8B6",font=("courier new",15))
    l5.place(x=40,y=70)
    e4=Entry(g,font=("calibri",15))
    e4.place(x=260,y=70)
    l6=Label(g,text="ConfirmPassword",width=15,bg="#6D214F",fg="#FFE8B6",font=("courier new",15))
    l6.place(x=40,y=120)
    e5=Entry(g,font=("calibri",15))
    e5.place(x=260,y=120)
    l7=Label(g,text="OTP",width=15,bg="#6D214F",fg="#FFE8B6",font=("courier new",15))
    l7.place(x=40,y=170)
    e6=Entry(g,font=("calibri",15))
    e6.place(x=260,y=170)
    b4=Button(g,text="Save",command=save,width=10,bg="#8B1E3F",fg="#FFD166",font=("calibri",15))
    b4.place(x=30,y=215)
    b3=Button(g,text="Send OTP",command=OTP,width=10,bg="#8B1E3F",fg="#FFD166",font=("calibri",15))
    b3.place(x=190,y=215)
    b5=Button(g,text="Verify OTP",command=verify,width=10,bg="#8B1E3F",fg="#FFD166",font=("calibri",15))
    b5.place(x=350,y=215)
    b10=Button(g,text="CLEAR",command=clear,width=20,bg="#6D1730",fg="#FFFFFF",font=("calibri",20))
    b10.place(x=100,y=280)
    
def login():
    c=Tk()
    def sales():
        d=Tk()
        d.title("DETAILS")
        d.geometry("500x500")
        d.config(bg="beige")
 #====================View Sales Details in Treeview=================
        def view():
            e=Toplevel(d)
            e.geometry("500x500")
            e.config(bg="pink")
            t=Label(e,text="Sales Details",width=20,bg="#4F3B4F",fg="#FFF8E7",font=("arial",20,"bold"))
            t.pack()
            tr=ttk.Treeview(e)
            c=Scrollbar(tr,orient=VERTICAL,command=tr.yview)
            tr.config(yscrollcommand=c.set,bg="#FFF8E7",fg="#332B33")
            c.pack(side=RIGHT,fill=Y)
            tr['columns']=['date','product','quantity','amount']
            tr.column('#0',width=0,stretch=NO)
            tr.column('#1',width=80)
            tr.column('#2',width=80)
            tr.column('#3',width=80)
            tr.column('#4',width=80)
            tr.heading('#0',text="")
            tr.heading('#1',text='Date')
            tr.heading('#2',text='Product')
            tr.heading('#3',text='Quantity')
            tr.heading('#4',text='Amount')
            tr.pack(side=LEFT,fill=BOTH,expand=True)
            con=sqlite3.connect('nithu25.db')
            cur=con.cursor()
            cur.execute('select date,product,quantity,amount from t8')
            f1=cur.fetchall()
            for i in f1:
                tr.insert('',END,values=(i))
            con.close()
#========================Print sales details====================
        def save():
                con=sqlite3.connect('nithu25.db')
                cur=con.cursor()
                qur="create table if not exists t8(date int,product varchar(50),quantity int,amount int)"
                cur.execute(qur)
                x=e10.get()
                x1=e7.get()
                x2=e8.get()
                x3=e9.get()
                datas=(x,x1,x2,x3)
                qur1="insert into t8(date,product,quantity,amount)values(?,?,?,?)"
                cur.execute(qur1,datas)
                con.commit()
                d='select*from t8'
                cur.execute(d)
                f=cur.fetchall()
                messagebox.showinfo("total sales",str(f))
#=======================delete a product saled================
        def delete():
            product=e7.get()
            answer=messagebox.askyesno("Confirm delete","Are you sure you want to delete this sales record?")
            if answer:
                con=sqlite3.connect("nithu25.db")
                cur=con.cursor()
                g="delete from t8 where product=?"
                cur.execute(g,(product,))
                con.commit()
                con.close()
                messagebox.showinfo("Delete","Record deleted successfully")
            else:
                d.destroy()
            
        l11=Label(d,text="SALES PAGE",width=20,bg="saddlebrown",fg="white",font=("seige UI",22,"bold"))
        l11.pack()
        o=Frame(d,bd=5,bg="saddlebrown",width=480,height=350)
        o.place(x=10,y=100)
        l14=Label(o,text="Date",width=15,bg="saddlebrown",fg="white",font=("seige UI",14,"bold"))
        l14.place(x=50,y=20)
        e10=Entry(o,font=("calibri",13),bg="white",fg="black")
        e10.place(x=230,y=20)
        l8=Label(o,text="Product",width=15,bg="saddlebrown",fg="white",font=("seige UI",14,"bold"))
        l8.place(x=50,y=90)
        e7=Entry(o,font=("calibri",13),bg="white",fg="black")
        e7.place(x=230,y=90)
        l9=Label(o,text="Quantity",width=15,bg="saddlebrown",fg="white",font=("seige UI",14,"bold"))
        l9.place(x=50,y=160)
        e8=Entry(o,font=("calibri",13),bg="white",fg="black")
        e8.place(x=230,y=160)
        l10=Label(o,text="Amount",width=15,bg="saddlebrown",fg="white",font=("seige UI",14,"bold"))
        l10.place(x=50,y=230)
        e9=Entry(o,font=("calibri",13),bg="white",fg="black")
        e9.place(x=230,y=230)
        b11=Button(o,text="View",width=13,bg="steelblue",fg="white",font=("seige UI",12,"bold"),command=view)
        b11.place(x=10,y=295)
        b12=Button(o,text="Save",width=13,bg="forestgreen",fg="black",font=("seige UI",12,"bold"),command=save)
        b12.place(x=160,y=295)
        b15=Button(o,text="Delete",width=13,bg="#8B3A3A",fg="white",font=("seige UI",12,"bold"),command=delete)
        b15.place(x=320,y=295)
    def purchase():
        d=Tk()
        d.title("DETAILS")
        d.geometry("500x500")
        d.config(bg="lightgrey")
#=================View Purchase Details in Treeview=================
        def view():
            e=Toplevel(d)
            e.geometry("500x500")
            t=Label(e,text="Purchase Details",width=20,bg="#4F3B4F",fg="#FFF8E7",font=("arial",20,"bold"))
            t.pack()
            tr=ttk.Treeview(e)
            c=Scrollbar(tr,orient=VERTICAL,command=tr.yview)
            tr.config(yscrollcommand=c.set)
            c.pack(side=RIGHT,fill=Y)
            tr['columns']=['date','product','quantity','amount']
            tr.column('#0',width=0,stretch=NO)
            tr.column('#1',width=80,stretch=4)
            tr.column('#2',width=80)
            tr.column('#3',width=80)
            tr.column('#4',width=80)
            tr.heading('#0',text="")
            tr.heading('#1',text='Date')
            tr.heading('#2',text='Product')
            tr.heading('#3',text='Quantity')
            tr.heading('#4',text='Amount')
            tr.pack(side=LEFT,fill=BOTH,expand=True)
            con=sqlite3.connect("nithu25.db")
            cur=con.cursor()
            qur="select date,product,quantity,amount from t7"
            cur.execute(qur)
            f1=cur.fetchall()
            for i in f1:
                tr.insert('',END,values=(i))
            con.close()
#========================Print Purchase details===================
        def save():
                con=sqlite3.connect('nithu25.db')
                cur=con.cursor()
                qur="create table if not exists t7(date int,product varchar(50),quantity int,amount int)"
                cur.execute(qur)
                x=e15.get()
                x1=e10.get()
                x2=e11.get()
                x3=e12.get()
                datas=(x,x1,x2,x3)
                qur1="insert into t7(date,product,quantity,amount)values(?,?,?,?)"
                cur.execute(qur1,datas)
                con.commit()
                d='select*from t7'
                cur.execute(d)
                f=cur.fetchall()
                messagebox.showinfo("Purchase Records",str(f))
#=======================delete a product purchased================
        def delete():
            product=e10.get()
            answer=messagebox.askyesno("Confirm delete","Are you sure you want to delete this purchase record?")
            if answer:
                con=sqlite3.connect("nithu25.db")
                cur=con.cursor()
                g="delete from t7 where product=?"
                cur.execute(g,(product,))
                con.commit()
                con.close()
                messagebox.showinfo("Delete","Record deleted successfully")
            else:
                d.destroy()
            
        l11=Label(d,text="PURCHASE PAGE",width=20,bg="navyblue",fg="white",font=("segoe UI",22,"bold"))
        l11.pack()
        p=Frame(d,bd=5,bg="navyblue",width=480,height=350)
        p.place(x=10,y=100)
        l21=Label(p,text="Date",width=15,bg="navyblue",fg="white",font=("segoe UI",14,"bold"))
        l21.place(x=50,y=20)
        e15=Entry(p,font=("calibri",13),bg="white",fg="black")
        e15.place(x=230,y=20)
        l8=Label(p,text="Product",width=15,bg="navyblue",fg="white",font=("segoe UI",14,"bold"))
        l8.place(x=50,y=90)
        e10=Entry(p,font=("calibri",13),bg="white",fg="black")
        e10.place(x=230,y=90)
        l9=Label(p,text="Quantity",width=15,bg="navyblue",fg="white",font=("segoe UI",14,"bold"))
        l9.place(x=50,y=160)
        e11=Entry(p,font=("calibri",13),bg="white",fg="black")
        e11.place(x=230,y=160)
        l10=Label(p,text="Amount",width=15,bg="navyblue",fg="white",font=("segoe UI",14,"bold"))
        l10.place(x=50,y=230)
        e12=Entry(p,font=("calibri",13),bg="white",fg="black")
        e12.place(x=230,y=230)
        b11=Button(p,text="View",width=13,bg="royalblue",fg="white",font=("segoe UI",12,"bold"),command=view)
        b11.place(x=10,y=295)
        b12=Button(p,text="Save",width=13,bg="green",fg="white",font=("segoe UI",12,"bold"),command=save)
        b12.place(x=160,y=295)
        b14=Button(p,text="Delete",width=13,bg="#8B2E3B",fg="white",font=("segoe UI",12,"bold"),command=delete)
        b14.place(x=320,y=295)
    def rep():
        t=Tk()
        t.title("report")
        t.geometry("500x500")
        t.config(bg="#F7F1E3")
#========================Calculate Profit=====================
        def pro():
            #Get total sales
            con=sqlite3.connect("nithu25.db")
            cur=con.cursor()
            qur="create table if not exists t8(date int,product varchar(50),quantity int,amount int)"
            cur.execute(qur)
            qur1="select coalesce(sum(amount),0) from t8"
            cur.execute(qur1)
            total_sales=cur.fetchone()[0]
            con.close()
            #Get total purchase
            con1=sqlite3.connect("nithu25.db")
            cur1=con1.cursor()
            qur="create table if not exists t7(date int,product varchar(50),quantity int,amount int)"
            cur1.execute(qur)
            qur1="select coalesce(sum(amount),0) from t7"
            cur1.execute(qur1)
            total_purchase=cur1.fetchone()[0]
            con1.close()
            #Display values
            e13.delete(0,END)
            e13.insert(0,total_sales)

            e14.delete(0,END)
            e14.insert(0,total_purchase)
            
            profit=abs(total_sales-total_purchase)
            loss=abs(total_purchase-total_sales)
            if total_sales>=total_purchase:
                e15.delete(0,END)
                e15.insert(0,profit)
            else:
                e15.delete(0,END)
                e15.insert(0,total_sales)
                e16.delete(0,END)
                e16.insert(0,loss)
       
        l13=Label(t,text="REPORT",width=20,bg="#6D1F3B",fg="#FFF8E7",font=("segoe UI",22,"bold"))
        l13.pack()
        l=Frame(t,bd=5,bg="#8B2942",width=480,height=350)
        l.place(x=10,y=100)
        l11=Label(l,text="Total Sales",width=15,bg="#8B2942",fg="#FFF8E7",font=("segoe UI",14,"bold"))
        l11.place(x=50,y=20)
        e13=Entry(l,font=("calibri",13),bg="#FFF8E7",fg="#3B1F2B")
        e13.place(x=230,y=20)
        l12=Label(l,text="Total Purchase",width=15,bg="#8B2942",fg="#FFF8E7",font=("segoe UI",14,"bold"))
        l12.place(x=50,y=90)
        e14=Entry(l,font=("calibri",13),bg="#FFF8E7",fg="#3B1F2B")
        e14.place(x=230,y=90)
        l13=Label(l,text="Profit",width=10,bg="#8B2942",fg="#FFF8E7",font=("segoe UI",14,"bold"))
        l13.place(x=50,y=160)
        e15=Entry(l,font=("calibri",13),bg="#FFF8E7",fg="#3B1F2B")
        e15.place(x=230,y=160)
        l16=Label(l,text="Loss",width=10,bg="#8B2942",fg="#FFF8E7",font=("segoe UI",14,"bold"))
        l16.place(x=50,y=230)
        e16=Entry(l,font=("calibri",13),bg="#FFF8E7",fg="#3B1F2B")
        e16.place(x=230,y=230)
        b13=Button(l,text="Calculate",width=15,bg="#D4AF37",fg="#3B1F2B",font=("segoe UI",14,"bold"),command=pro)
        b13.place(x=155,y=290)
    def stock():
        n=Toplevel()
        n.title("Stock Update")
        n.geometry("500x500")
        n.config(bg="#F5F1E8")
        t=Label(n,text="Stock Update",width=20,bg="#4F3B4F",fg="#FFF8E7",font=("arial",20,"bold"))
        t.pack()
        tr=ttk.Treeview(n)
        c=Scrollbar(tr,orient=VERTICAL,command=tr.yview)
        tr.config(yscrollcommand=c.set)
        c.pack(side=RIGHT,fill=Y)
        tr['columns']=['product','purchase','sales','stock']
        tr.column('#0',width=0,stretch=NO)
        tr.column('#1',width=80)
        tr.column('#2',width=80)
        tr.column('#3',width=80)
        tr.column('#4',width=80)
        tr.heading('#0',text="")
        tr.heading('#1',text='Product')
        tr.heading('#2',text='Purchased')
        tr.heading('#3',text='Sold')
        tr.heading('#4',text='Stock')
        tr.pack(side=LEFT,fill=BOTH,expand=True)
        con=sqlite3.connect("nithu25.db")
        cur=con.cursor()
        qur="select product from t8 union select product from t7"
        cur.execute(qur)
        f1=cur.fetchall()
        for i in f1:
            product=i[0]
#===================Total purchased==================
            qur1="select coalesce (sum(quantity),0) from t7 where product=?"
            cur.execute(qur1,(product,))
            p=cur.fetchone()[0]
#===================Total sold======================
            qur2="select coalesce (sum(quantity),0) from t8 where product=?"
            cur.execute(qur2,(product,))
            s=cur.fetchone()[0]
#==================Available stock=================
            stock=p-s
            tr.insert("",END,values=(product,p,s,stock))
        con.close()
        
    mb=Menu(c)
    fm=Menu(mb,bg="white",fg="black",activebackground="royalblue",activeforeground="white")
    mb.add_cascade(label='File',menu=fm)
    fm.add_command(label='Sales',command=sales)
    fm.add_command(label='Purchase',command=purchase)
    fm.add_command(label='=========')
    fm.add_command(label='Report',command=rep)
    fm.add_command(label='Stock',command=stock)
    c.config(menu=mb)

a.title("Login Page")
a.geometry("500x500")
a.config(bg="beige")
#============================Login page=========================
l3=Label(a,text="PROJECT",width=15,bg="lightseagreen",fg="white",font=("segoe UI",20,"bold"))
l3.place(x=130,y=0)
f=Frame(a,bd=5,bg="teal",width=480,height=330)
f.place(x=10,y=100)
l1=Label(f,text="EMAIL ID",width=13,bg="teal",fg="white",font=("calibri",10,"bold"))
l1.place(x=80,y=80)
e1=Entry(f,bg="white",fg="black")
e1.place(x=190,y=80)
l2=Label(f,text="Password",width=13,bg="teal",fg="white",font=("calibri",10,"bold"))
l2.place(x=80,y=150)
e2=Entry(f,show="*",bg="white")
e2.place(x=190,y=150)
b3=Button(f,text="SHOW",width=8,bg="steelblue",fg="white",font=("calibri",13,"bold"),command=show)
b3.place(x=370,y=145)
b1=Button(f,text="Register",width=8,bg="teal",fg="white",font=("calibri",13,"bold"),command=register)
b1.place(x=120,y=220)
b2=Button(f,text="Login",width=8,bg="forestgreen",fg="white",font=("calibri",13,"bold"),command=login)
b2.place(x=240,y=220)
b2=Button(f,text="CLEAR",width=8,bg="maroon",fg="white",font=("calibri",13,"bold"),command=clr)
b2.place(x=370,y=220)
