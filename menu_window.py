from tkinter import *
import mysql.connector as mys
import os
from tkinter.messagebox import *
mycon=mys.connect(host="localhost",user="root",passwd="admin",database="department_store")
mycur=mycon.cursor()
mywin=Tk()
mywin.resizable(False,False)
user=StringVar()
passwrd=StringVar()
result=StringVar()
s=StringVar()
def check(a=1):
    mycur.execute("select * from passwd")
    data = mycur.fetchone()
    u=data[0]
    p=data[1]
    p1=passwrd.get()
    u1=user.get()
    s.set(False)
    if p== p1 and u==u1:
        result.set("login successfully")
        s.set(True)
        mywin.destroy()
    else:
        result.set("login failed")
        showinfo("securtiy","LOGIN FAILED")
        
def defocus(a):
    e2.focus()
img_1=PhotoImage(file="images/login.png") 
img_2=PhotoImage(file="images/lock.png")
mywin.title(":::LOGIN WINDOW:::")
mywin.geometry("350x150+500+300")
##mywin.configure(bg="grey")
mywin.columnconfigure(1,weight=1)
mywin.columnconfigure(2,weight=3)
mywin.rowconfigure(1,weight=1)
mywin.rowconfigure(2,weight=1)
mywin.rowconfigure(3,weight=1)
L1=Label(mywin,text="USERNAME").grid(row=1,column=1,sticky=W,padx=5,pady=5)
L2=Label(mywin,text="PASSWORD").grid(row=2,column=1,sticky=W,padx=5,pady=5)
e1=Entry(mywin,textvariable=user)
e2=Entry(mywin,textvariable=passwrd,show="*")
b1=Button(mywin,text="LOGIN",image=img_1,command=check).grid(row=3,column=1,padx=5,pady=5)
L3=Label(mywin,textvariable=result).grid(row=3,column=2,sticky=EW,padx=5,pady=5)
e1.bind("<Return>",defocus)
e1.focus()
e1.grid(row=1,column=2,sticky=EW,padx=5,pady=5)
e2.bind("<Return>",check)
e2.grid(row=2,column=2,sticky=EW,padx=5,pady=5)
mywin.mainloop()
if s.get():
    splash_root=Tk()
    splash_root.geometry("1000x1000")
    splash_root.title("loading screen")
    img2=PhotoImage(file="images/loadng.gif")
    Label(splash_root,image=img2,bg="grey").pack(fill=BOTH,expand=True)
    def main():
        splash_root.destroy()
        mywin=Tk()
        mywin.title("..::Menu:::..")
        mywin.iconbitmap("images/icon_menu.ico")
        mywin.geometry("1000x1000+600+300")
        img1=PhotoImage(file="images/menu_image.png")
        L1=Label(mywin,image=img1,bg="grey").pack(fill=BOTH,expand=True)
        menubar=Menu(mywin)
        def p_add():
            from tkinter.scrolledtext import ScrolledText
            import mysql.connector as mys
            import os
            root=Toplevel(mywin)
            root.title("..::Add Product Info::..")
            root.iconbitmap("addicon.ico")
            root.geometry("350x300+500+200")
            root.resizable(False,False)
            f1=Frame(root)
            f2=Frame(root)
            mycon=mys.connect(host="localhost",user="root",passwd="admin",database="department_store")
            mycur=mycon.cursor()
            f1.rowconfigure(1,weight=1)
            f1.rowconfigure(2,weight=1)
            f1.rowconfigure(3,weight=1)
            f1.rowconfigure(4,weight=1)
            f1.columnconfigure(1,weight=1)
            f1.columnconfigure(2,weight=3)
            pname=StringVar()
            pid=StringVar()
            mrp=StringVar()
            x=StringVar()
            st = ScrolledText(f2, width=50,  height=10)

            mycur.execute("select * from product_info")
            d=mycur.fetchall()
            st.insert("end","%-10s"%"PID"," ","%-20s"%"PRODUCT NAME"," ","%-10s"%"MRP"+"\n")
            st.insert("end","-"*40+"\n")
            for y in d:
                st.insert("end","%-10s"%y[0]," ","%-20s"%y[1]," ","%-3s"%"Rs"," ","%-10s"%str(y[2])+"\n")
            def add():
                a=pid.get()
                b=pname.get()
                try :
                    c=int(mrp.get())
                    query="insert into product_info values('{m}','{n}',{p})".format(m=a,n=b,p=c)
                    mycur.execute(query)
                    mycon.commit()
                    x.set("**Record Added**")
                    st['state'] = 'normal'
                    st.insert("end","%-10s"%a," ","%-20s"%b," ","%-3s"%"Rs"," ","%-10s"%str(c)+"\n")
                    st['state'] = 'disabled'
                except:
                    x.set("!!Error!!")
                    

            Label(f1,text="Product ID").grid(row=1,column=1)
            Label(f1,text="Product Name").grid(row=2,column=1)
            Label(f1,text="MRP").grid(row=3,column=1,sticky=E)
            Label(f1,textvariable=x).grid(row=4,column=2,sticky=E)
            e1=Entry(f1,textvariable=pid).grid(row=1,column=2,sticky=W)
            e2=Entry(f1,textvariable=pname).grid(row=2,column=2,sticky=W)
            e3=Entry(f1,textvariable=mrp).grid(row=3,column=2,sticky=W)
            b1=Button(f1,text="Add",command=add).grid(row=4,column=2,sticky=W)
            f1.pack()
            f2.pack()
            st['state'] = 'disabled'
            st.pack()


        def p_show():
            from tkinter.scrolledtext import ScrolledText
            import mysql.connector as mys
            import os
            root=Toplevel(mywin)
            root.title("..::Show Product Info::..")
            root.iconbitmap("addicon.ico")
            root.geometry("350x300+500+200")
            root.resizable(False,False)
            mycon=mys.connect(host="localhost",user="root",passwd="admin",database="department_store")
            mycur=mycon.cursor()
            root.rowconfigure(1,weight=1)
            root.rowconfigure(2,weight=1)
            root.rowconfigure(3,weight=1)
            root.rowconfigure(4,weight=1)
            root.columnconfigure(1,weight=1)
            root.columnconfigure(2,weight=3)
            count=0
            pname=StringVar()
            pid=StringVar()
            mrp=StringVar()
            x=StringVar()
            st = ScrolledText(root)
            mycur.execute("select * from product_info")
            d=mycur.fetchall()
            st.insert("end","%-10s"%"PID"," ","%-20s"%"PRODUCT NAME"," ","%-10s"%"MRP"+"\n")
            st.insert("end","-"*40+"\n")
            for y in d:
                st.insert("end","%-10s"%y[0]," ","%-20s"%y[1]," ","%-3s"%"Rs"," ","%-10s"%str(y[2])+"\n")
                count+=1
            st.insert("end","-"*40+"\n")
            st.insert("end","Total number of product present="+str(count))
            st['state'] = 'disabled'
            st.pack()
                
        def p_search():
            from tkinter.scrolledtext import ScrolledText
            import mysql.connector as mys
            #database work
            mycon=mys.connect(host="localhost",user="root",passwd="admin",database="department_store")
            mycur=mycon.cursor()
            query="select * from product_info"
            mycur.execute(query)
            l=mycur.fetchall()
            data=[]
            for x in l:
                data.append(list(x))

            win1=Toplevel(mywin)
            win1.iconbitmap("images/search.ico")
            win1.title("..::Search Product::..")
            win1.geometry("350x300+500+200")
            win1.resizable(False,False)
            f1=Frame(win1)
            f2=Frame(win1)
            f1.rowconfigure(1,weight=1)
            f1.rowconfigure(2,weight=1)
            f1.rowconfigure(4,weight=1)
            f1.columnconfigure(1,weight=1)
            f1.columnconfigure(2,weight=3)
            pid=StringVar()
            pname=StringVar()
            st = ScrolledText(f2)
            def search(c):
                if c==1:
                    b=pid.get()
                else:
                    b=pname.get() 
                st.delete("1.0","end")
                st.insert("end","%-10s"%"PID"," ","%-20s"%"PRODUCT NAME"," ","%-10s"%"MRP"+"\n")
                st.insert("end","-"*40+"\n")
                count=0
                s=False
                try:
                    for y in data:
                        if b==y[0]:
                            st.insert("end","%-10s"%y[0]," ","%-20s"%y[1]," ","%-3s"%"Rs"," ","%-5s"%str(y[2])+'\n')
                            s=True
                            count+=1
                        elif b==y[1]:
                            st.insert('end',"%-10s"%y[0]," ","%-20s"%y[1]," ","%-3s"%"Rs"," ","%-5s"%str(y[2])+'\n')
                            s=True
                            count+=1
                    if s:
                        st.insert("end","-"*40+"\n")
                        st.insert("end","Total Record Found="+str(count))
                    else:
                        st.insert('end'," "*5+"!!!!NOT FOUND!!!!"+"\n")
                            
                except:
                    st.insert("end","!!!!!ERROR!!!!!!!")
                    
                    
            Label(f1,text="Product id").grid(row=1,column=1)
            Label(f1,text="Product name").grid(row=3,column=1)
            Label(f1,text="OR").grid(row=2,columnspan=2)
            Entry(f1,textvariable=pid).grid(row=1,column=2)
            Entry(f1,textvariable=pname).grid(row=3,column=2)
            Button(f1,text="Search",command=lambda: search(1)).grid(row=1,column=2,sticky=E)
            Button(f1,text="Search",command=lambda: search(2)).grid(row=3,column=2,sticky=E)
            f1.pack()
            f2.pack()
            st.pack()
        def p_edit():
            from tkinter import ttk
            import mysql.connector as mys

            root=Toplevel(mywin)
            root.resizable(False,False)
            root.geometry('350x200')
            root.title("..::Edit")
            root.iconbitmap("addicon.ico")
            ID=StringVar()
            opt=StringVar()
            result=StringVar()
            newv=StringVar()
            root.rowconfigure(1,weight=1)
            root.rowconfigure(2,weight=1)
            root.rowconfigure(3,weight=1)
            root.rowconfigure(4,weight=1)
            root.columnconfigure(1,weight=1)
            root.columnconfigure(2,weight=3)
            root.columnconfigure(3,weight=1)
            Label(root,text="Product ID").grid(row=1,column=1,sticky=E)
            Label(root,text="Options").grid(row=2,column=1,sticky=E)
            Label(root,text="New value").grid(row=3,column=1,sticky=E)
            Label(root,textvariable=result).grid(row=4,column=2,sticky=E)
            e1=Entry(root,textvariable=ID).grid(row=1,column=2,sticky=W)
            e2=Entry(root,textvariable=newv).grid(row=3,column=2,sticky=W)
            cb= ttk.Combobox(root, textvariable=opt)
            cb["values"]=['product name','mrp']
            cb.grid(row=2,column=2,stick=W)
            mycon=mys.connect(host="localhost",user="root",passwd="admin",database="department_store")
            mycur=mycon.cursor()
            def update():
                mycur.execute("select * from product_info")
                d=mycur.fetchall()
                option=opt.get()
                IDd=ID.get()
                try:
                    for x in d:
                        if x[0]==IDd:
                            if option=='product name':
                                new_value=newv.get()
                                query='update product_info set pname="{}" where pid="{}"'.format(new_value,IDd)
                                mycur.execute(query)
                                mycon.commit()
                            if option=='mrp':
                                new_value=int(newv.get())
                                query='update product_info set price={} where pid="{}"'.format(new_value,IDd)
                                mycur.execute(query)
                                mycon.commit()
                            result.set("!!RECORD UPDATE!!")
                except:
                    result.set("XX ERROR XX")
                        
            B1=Button(root,text="UPDATE",command=update).grid(row=4,column=3)
        def p_stock():
            from tkinter import ttk
            import mysql.connector as mys
            mycon=mys.connect(host="localhost",user="root",passwd="admin",database="department_store")
            mycur=mycon.cursor()
            mycur.execute("select * from product_info")
            d=mycur.fetchall()
            l=[]
            for x in d:
                l.append(x[0])
            root=Toplevel(mywin)
            root.title("..::Add Product stock Info::..")
            root.iconbitmap("addicon.ico")
            root.geometry("450x200+500+200")
            root.resizable(False,False)
            qty=StringVar()
            ID=StringVar()
            dd=StringVar()
            dm=StringVar()
            dy=StringVar()
            result=StringVar()
            def add_stock():
                try:
                    date=str(dd.get())
                    month=str(dm.get())
                    year=str(dy.get())
                    pid=ID.get()
                    quantity=int(qty.get())
                    query="insert into product_stock values('{}-{}-{}','{}',{})".format(year,month,date,pid,quantity)
                    mycur.execute(query)
                    mycon.commit()
                    result.set("!!!RECORD ADDDED SUCCESSFULLY!!!")
                    showinfo("Result","RECORD ADDDED SUCCESSFULLY")
                except:
                    result.set("XXXX ERROR XXXX")
                
            root.rowconfigure(1,weight=1)
            root.rowconfigure(2,weight=1)
            root.rowconfigure(3,weight=1)
            root.rowconfigure(4,weight=2)
            root.columnconfigure(1,weight=1)
            root.columnconfigure(2,weight=1)
            root.columnconfigure(3,weight=3)
            root.columnconfigure(4,weight=1)
            Label(root,text="Product ID").grid(row=2,column=2,stick=W)
            Label(root,text="Enter quantity").grid(row=3,column=2,stick=W)
            Label(root,text="Date").grid(row=1,column=1,stick=W)
            Label(root,textvariable=result).grid(row=4,column=3,stick=W)
            e1=Entry(root,textvariable=qty).grid(row=3,column=3,stick=W)
            b1=Button(root,text='Add',command=add_stock).grid(row=4,column=4,stick=E)
            cb1=ttk.Combobox(root, textvariable=dd)
            cb2=ttk.Combobox(root, textvariable=dm)
            cb3=ttk.Combobox(root, textvariable=dy)
            cb= ttk.Combobox(root, textvariable=ID)
            cb["values"]=l
            cb1["values"]=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31]
            cb2["values"]=[1,2,3,4,5,6,7,8,9,10,11,12]
            cb3['values']=[2023,2024,2025,2026,2027,2028,2029,2030]
            cb['state']='normal'
            cb1['state']='normal'
            cb2['state']='normal'
            cb3['state']='normal'
            cb.grid(row=2,column=3,sticky=W)
            cb1.grid(row=1,column=2)
            cb2.grid(row=1,column=3)
            cb3.grid(row=1,column=4)
        def s_add():
            from tkinter import ttk
            import mysql.connector as mys
            root=Toplevel(mywin)
            root.resizable(False,False)
            root.iconbitmap("addicon.ico")
            root.title("..::: Sales Record:::..")
            root.rowconfigure(1,weight=1)
            root.rowconfigure(2,weight=1)
            root.rowconfigure(3,weight=1)
            root.rowconfigure(4,weight=1)
            root.rowconfigure(5,weight=1)
            root.rowconfigure(6,weight=1)
            root.rowconfigure(7,weight=1)
            root.columnconfigure(1,weight=1)
            root.columnconfigure(2,weight=1)
            root.columnconfigure(3,weight=1)
            root.columnconfigure(4,weight=1)
            dd=StringVar()
            dm=StringVar()
            dy=StringVar()
            pid=StringVar()
            cid=StringVar()
            pname=StringVar()
            qty=StringVar()
            mrp=StringVar()
            result=StringVar()
            cb1=ttk.Combobox(root,textvariable=dd)
            cb2=ttk.Combobox(root,textvariable=dm)
            cb3=ttk.Combobox(root,textvariable=dy)
            cb1["values"]=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31]
            cb2["values"]=[1,2,3,4,5,6,7,8,9,10,11,12]
            cb3['values']=[2023,2024,2025,2026,2027,2028,2029,2030]
            cb1.grid(row=1,column=2,sticky=W)
            cb2.grid(row=1,column=3,sticky=W)
            cb3.grid(row=1,column=4,sticky=W)
            Label(root,textvariable=result).grid(row=7,column=2)
            Label(root,text='Date').grid(row=1,column=1)
            Label(root,text='enter PID').grid(row=2,column=1)
            Label(root,text='enter CID').grid(row=3,column=1)
            Label(root,text="pname").grid(row=4,column=1)
            Label(root,text="mrp").grid(row=5,column=1)
            Label(root,text='quantity').grid(row=6,column=1)
            e1=Entry(root,textvariable=pid).grid(row=2,column=2)
            e2=Entry(root,textvariable=cid).grid(row=3,column=2)
            Label(root,textvariable=pname).grid(row=4,column=2)
            Label(root,textvariable=mrp).grid(row=5,column=2)
            e3=Entry(root,textvariable=qty).grid(row=6,column=2)
            def add():
                try:
                    dd_=dd.get()
                    dm_=dm.get()
                    dy_=dy.get()
                    pid_=pid.get()
                    cid_=cid.get()
                    cid_=cid_.strip()
                    qty_=int(qty.get())
                    pname_=pname.get()
                    mrp_=int(mrp.get())
                    mycon=mys.connect(host="localhost",user="root",passwd="admin",database="department_store")
                    mycur=mycon.cursor()
                    query="insert into sales values('{}-{}-{}','{}','{}','{}',{},{})".format(dy_,dm_,dd_,cid_,pid_,pname_,qty_,mrp_)
                    mycur.execute(query)
                    mycon.commit()
                    result.set("!! record added successfully !!")
                except:
                    result.set("XX ERROR XX")
            def fetch():
                pid_=pid.get()
                mycon=mys.connect(host="localhost",user="root",passwd="admin",database="department_store")
                mycur=mycon.cursor()
                mycur.execute("select * from product_info")
                d=mycur.fetchall()
                r=False
                for x in d:
                    if x[0]==pid_:
                        pname.set(x[1])
                        mrp.set(x[2])
                        cid.set(" ")
                        qty.set(" ")
                        r=True
                if r:
                    pass
                else:
                    pname.set("invalid PID")
                    mrp.set("invalid PID")
                result.set(" ")
                    
                    
            b1=Button(root,text="Add",command=add).grid(row=6,column=4)
            b1=Button(root,text="Fetch",command=fetch).grid(row=4,column=4)
        def s_show():
            from tkinter.scrolledtext import ScrolledText
            import mysql.connector as mys
            root=Toplevel(mywin)
            root.title("..::Show Product Info::..")
            root.iconbitmap("addicon.ico")
            root.geometry("750x300+500+200")
            root.resizable(False,False)
            mycon=mys.connect(host="localhost",user="root",passwd="admin",database="department_store")
            mycur=mycon.cursor()
            root.rowconfigure(1,weight=1)
            root.rowconfigure(2,weight=1)
            root.rowconfigure(3,weight=1)
            root.rowconfigure(4,weight=1)
            root.columnconfigure(1,weight=1)
            root.columnconfigure(2,weight=3)
            pname=StringVar()
            pid=StringVar()
            mrp=StringVar()
            x=StringVar()
            st = ScrolledText(root)
            mycur.execute("select * from sales")
            d=mycur.fetchall()
            st.insert("end","%-20s"%"Date"," ","%-10s"%"CID"," ","%-10s"%"PID"," ","%-20s"%"PNAME"," ","%-10s"%"qty"," ","%-10s"%"mrp"+"\n")
            st.insert("end","-"*80+"\n")
            for y in d:
                st.insert("end","%-20s"%y[0]," ","%-10s"%y[1]," ","%-10s"%y[2]," ","%-20s"%y[3]," ","%-10s"%str(y[4])," ","%-10s"%str(y[5])+"\n")
            st['state'] = 'disabled'
            st.pack()

        def s_search():
            from tkinter.scrolledtext import ScrolledText
            import mysql.connector as mys
            from tkinter import ttk
            import datetime as dat
            #database work
            mycon=mys.connect(host="localhost",user="root",passwd="admin",database="department_store")
            mycur=mycon.cursor()
            query="select * from sales"
            mycur.execute(query)
            l=mycur.fetchall()
            data=[]
            for x in l:
                data.append(list(x))

            win1=Toplevel(mywin)
            win1.iconbitmap("images/search.ico")
            win1.title("..::Search customer::..")
            win1.geometry("750x400+500+200")
            win1.resizable(False,False)
            f1=Frame(win1)
            f2=Frame(win1)
            f1.rowconfigure(1,weight=1)
            f1.rowconfigure(2,weight=1)
            f1.rowconfigure(4,weight=1)
            f1.columnconfigure(1,weight=1)
            f1.columnconfigure(2,weight=3)
            f1.columnconfigure(3,weight=3)
            f1.columnconfigure(4,weight=3)
            dd=StringVar()
            dm=StringVar()
            dy=StringVar()
            cb1=ttk.Combobox(f1,textvariable=dd)
            cb2=ttk.Combobox(f1,textvariable=dm)
            cb3=ttk.Combobox(f1,textvariable=dy)
    ##        cb1["values"]=["01","02","03","04","05","06","07","08","09","10","11","12","13","14","15","16","17","18","19","20","21","22","23","24","25","26","27","28","29","30","31"]
    ##        cb2["values"]=["01","02","03","04","05","06","07","08","09","10","11","12"]
    ##        cb3['values']=["2023","2024","2025","2026","2027","2028","2029","2030"]
            cb1["values"]=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31]
            cb2["values"]=[1,2,3,4,5,6,7,8,9,10,11,12]
            cb3['values']=[2023,2024,2025,2026,2027,2028,2029,2030]
            cb1.grid(row=1,column=2,sticky=W)
            cb2.grid(row=1,column=3,sticky=W)
            cb3.grid(row=1,column=4,sticky=W)
            
            st = ScrolledText(f2)
            def search():
                dd_=int(dd.get())
                dm_=int(dm.get())
                dy_=int(dy.get())
                b=dat.date(dy_, dm_, dd_)
                st.delete("1.0","end")
                st.insert("end","%-20s"%"Date"," ","%-10s"%"CID"," ","%-10s"%"PID"," ","%-20s"%"PNAME"," ","%-10s"%"qty"," ","%-10s"%"mrp"+"\n")
                st.insert("end","-"*80+"\n")
                count=0
                try:
                    s=False
                    for y in data:
                        if b==y[0]:
                            st.insert("end","%-20s"%y[0]," ","%-10s"%y[1]," ","%-10s"%y[2]," ","%-20s"%y[3]," ","%-10s"%str(y[4])," ","%-10s"%str(y[5])+"\n")
                            s=True
                            count+=1
                    if s:
                        st.insert("end","-"*80+"\n")
                        st.insert("end","Total Record Found="+str(count))
                    else:
                        st.insert('end'," "*5+"!!!!NOT FOUND!!!!"+"\n")
                except:
                    st.insert("end","!!!!!ERROR!!!!!!!")
                    
                    
            Label(f1,text="Date").grid(row=1,column=1)
            Button(f1,text="Search",command=search).grid(row=2,column=3,sticky=E)
            f1.pack()
            f2.pack()
            st.pack()

        def c_add():
            import mysql.connector as mys
            mycon=mys.connect(host="localhost",user="root",passwd="admin",database="department_store")
            mycur=mycon.cursor()
            root=Toplevel(mywin)
            root.geometry('350x200')
            root.resizable(False,False)
            root.iconbitmap("addicon.ico")
            root.title("..:: ADD CUSTOMER ::..")
            root.rowconfigure(1,weight=1)
            root.rowconfigure(2,weight=1)
            root.rowconfigure(3,weight=1)
            root.rowconfigure(4,weight=1)
            root.rowconfigure(5,weight=1)
            root.columnconfigure(1,weight=1)
            root.columnconfigure(2,weight=2)
            root.columnconfigure(3,weight=1)
            Label(root,text="CID").grid(row=1,column=1,sticky=W)
            Label(root,text="Customer name").grid(row=2,column=1,sticky=W)
            Label(root,text="Contact number").grid(row=3,column=1,sticky=W)
            Label(root,text="email address").grid(row=4,column=1,sticky=W)
            cid=StringVar()
            cname=StringVar()
            cnt=StringVar()
            emd=StringVar()
            Entry(root,textvariable=cid).grid(row=1,column=2,sticky=EW)
            Entry(root,textvariable=cname).grid(row=2,column=2,sticky=EW)
            Entry(root,textvariable=cnt).grid(row=3,column=2,sticky=EW)
            Entry(root,textvariable=emd).grid(row=4,column=2,sticky=EW)
            def add():
                try:
                    cid_=cid.get()
                    cname_=cname.get()
                    cnt_=int(cnt.get())
                    emd_=emd.get()
                    query ="insert into vip_custmer values('{}','{}',{},'{}')".format(cid_,cname_,cnt_,emd_)
                    mycur.execute(query)
                    mycon.commit()
                    showinfo("Record","CUSTOMER ADDED SUCCESSFULLY")
                except:
                    showinfo("Result","ERROR")
            b1=Button(root,text="ADD",command=add).grid(row=5,column=3)

           
        def c_show():
            from tkinter.scrolledtext import ScrolledText
            import mysql.connector as mys
            import os
            root=Toplevel(mywin)
            root.title("..::Show Product Info::..")
            root.iconbitmap("addicon.ico")
            root.geometry("750x400+500+200")
            root.resizable(False,False)
            mycon=mys.connect(host="localhost",user="root",passwd="admin",database="department_store")
            mycur=mycon.cursor()
            root.rowconfigure(1,weight=1)
            root.rowconfigure(2,weight=1)
            root.rowconfigure(3,weight=1)
            root.rowconfigure(4,weight=1)
            root.columnconfigure(1,weight=1)
            root.columnconfigure(2,weight=3)
            count=0
            pname=StringVar()
            pid=StringVar()
            mrp=StringVar()
            x=StringVar()
            st = ScrolledText(root)
            mycur.execute("select * from vip_custmer")
            d=mycur.fetchall()
            st.insert("end","%-10s"%"CID"," ","%-20s"%"CUSTOMER NAME"," ","%-20s"%"CONTACT"," ","%-40s"%"EMAIL ID"+"\n")
            st.insert("end","-"*80+"\n")
            for y in d:
                st.insert("end","%-10s"%y[0]," ","%-20s"%y[1]," ","%-20s"%str(y[2])," ","%-40s"%y[3]+"\n")
                count+=1
            st.insert("end","-"*80+"\n")
            st.insert("end","Total number of product present="+str(count))
            st['state'] = 'disabled'
            st.pack()

        def c_show_extra():
            from tkinter.scrolledtext import ScrolledText
            import mysql.connector as mys
            #database work
            mycon=mys.connect(host="localhost",user="root",passwd="admin",database="department_store")
            mycur=mycon.cursor()
            query="select * from sales"
            mycur.execute(query)
            l=mycur.fetchall()
            data=[]
            for x in l:
                data.append(list(x))

            win1=Toplevel(mywin)
            win1.iconbitmap("images/search.ico")
            win1.title("..::Search customer::..")
            win1.geometry("750x400+500+200")
            win1.resizable(False,False)
            f1=Frame(win1)
            f2=Frame(win1)
            f1.rowconfigure(1,weight=1)
            f1.rowconfigure(2,weight=1)
            f1.rowconfigure(4,weight=1)
            f1.columnconfigure(1,weight=1)
            f1.columnconfigure(2,weight=3)
            cid=StringVar()
            st = ScrolledText(f2)
            def search():
                b=cid.get()
                b=b.strip()
                st.delete("1.0","end")
                st.insert("end","%-20s"%"Date"," ","%-10s"%"CID"," ","%-10s"%"PID"," ","%-20s"%"PNAME"," ","%-10s"%"qty"," ","%-10s"%"mrp"+"\n")
                st.insert("end","-"*80+"\n")
                count=0
                try:
                    s=False
                    for y in data:
                        if b==y[1]:
                            st.insert("end","%-20s"%y[0]," ","%-10s"%y[1]," ","%-10s"%y[2]," ","%-20s"%y[3]," ","%-10s"%str(y[4])," ","%-10s"%str(y[5])+"\n")
                            s=True
                            count+=1
                    if s:
                        st.insert("end","-"*80+"\n")
                        st.insert("end","Total Record Found="+str(count))
                    else:
                        st.insert('end'," "*5+"!!!!NOT FOUND!!!!"+"\n")
                except:
                    st.insert("end","!!!!!ERROR!!!!!!!")
                    
                    
            Label(f1,text="Customer id").grid(row=1,column=1)
            Entry(f1,textvariable=cid).grid(row=1,column=2)
            Button(f1,text="Search",command=search).grid(row=1,column=2,sticky=E)
            f1.pack()
            f2.pack()
            st.pack()
        def c_search():
            from tkinter.scrolledtext import ScrolledText
            import mysql.connector as mys
            #database work
            mycon=mys.connect(host="localhost",user="root",passwd="admin",database="department_store")
            mycur=mycon.cursor()
            query="select * from vip_custmer"
            mycur.execute(query)
            l=mycur.fetchall()
            data=[]
            for x in l:
                data.append(list(x))

            win1=Toplevel()
            win1.iconbitmap("images/search.ico")
            win1.title("..::Search customer::..")
            win1.geometry("750x400+500+200")
            win1.resizable(False,False)
            f1=Frame(win1)
            f2=Frame(win1)
            f1.rowconfigure(1,weight=1)
            f1.rowconfigure(2,weight=1)
            f1.rowconfigure(4,weight=1)
            f1.columnconfigure(1,weight=1)
            f1.columnconfigure(2,weight=3)
            pid=StringVar()
            pname=StringVar()
            st = ScrolledText(f2)
            def search(c):
                if c==1:
                    b=pid.get()
                else:
                    b=pname.get() 
                st.delete("1.0","end")
                st.insert("end","%-10s"%"CID"," ","%-20s"%"CUSTOMER NAME"," ","%-20s"%"CONTACT"," ","%-40s"%"EMAIL ID"+"\n")
                st.insert("end","-"*80+"\n")
                count=0
                s=False
                try:
                    for y in data:
                        if b==y[0]:
                            st.insert("end","%-10s"%y[0]," ","%-20s"%y[1]," ","%-20s"%str(y[2])," ","%-40s"%y[3]+"\n")
                            s=True
                            count+=1
                        elif b==y[1]:
                            st.insert("end","%-10s"%y[0]," ","%-20s"%y[1]," ","%-20s"%str(y[2])," ","%-40s"%y[3]+"\n")
                            s=True
                            count+=1
                    if s:
                        st.insert("end","-"*80+"\n")
                        st.insert("end","Total Record Found="+str(count))
                    else:
                        st.insert('end'," "*5+"!!!!NOT FOUND!!!!"+"\n")
                            
                except:
                    st.insert("end","!!!!!ERROR!!!!!!!")
                    
                    
            Label(f1,text="Customer id").grid(row=1,column=1)
            Label(f1,text="Customer name").grid(row=3,column=1)
            Label(f1,text="OR").grid(row=2,columnspan=2)
            Entry(f1,textvariable=pid).grid(row=1,column=2)
            Entry(f1,textvariable=pname).grid(row=3,column=2)
            Button(f1,text="Search",command=lambda: search(1)).grid(row=1,column=2,sticky=E)
            Button(f1,text="Search",command=lambda: search(2)).grid(row=3,column=2,sticky=E)
            f1.pack()
            f2.pack()
            st.pack()

        def c_edit():
            pass
        mywin.config(menu=menubar)
        product_menu=Menu(menubar)
        product_menu.add_command(label="Add Product",command=p_add)
        product_menu.add_command(label="Add Product Stock",command=p_stock)
        product_menu.add_command(label="Show product",command=p_show)
        product_menu.add_command(label="Search",command=p_search)
        product_menu.add_command(label="Edit",command=p_edit)
        menubar.add_cascade(label="Product Info",menu=product_menu)
        sales_menu=Menu(menubar)
        sales_menu.add_command(label="Add records",command=s_add)
        sales_menu.add_command(label="Show Records",command=s_show)
        sales_menu.add_command(label="Search Records",command=s_search)
        menubar.add_cascade(label="Sales Info",menu=sales_menu)
        customer_menu=Menu(menubar)
        customer_menu.add_command(label="Add customer",command=c_add)
        customer_menu.add_command(label="Show customer",command=c_show)
        customer_menu.add_command(label="Search",command=c_search)
        customer_menu.add_command(label="Show customer purchase details",command=c_show_extra)
        menubar.add_cascade(label="V.I.P Customer",menu=customer_menu)
        menubar.add_command(label="Exit",command=mywin.destroy)
        mywin.mainloop()
    splash_root.after(3000, main)
    splash_root.mainloop()

