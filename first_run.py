import mysql.connector as mys
mycon=mys.connect(host="localhost",user="root",passwd="admin")
mycur=mycon.cursor()
q0='create database if not exists department_store'
q01='use department_store'
q02='drop table if exists passwd'
q1 = 'create table passwd(username varchar(20), passwd varchar(20))'
q2 = 'insert into passwd values("admin","1235")'
q3 = 'create table if not exists product_info(pid varchar(10) primary key, pname varchar(20),price int)'
q03='create table if not exists product_stock(date date,pid varchar(10) , pname varchar(20),qty int)'
q4 = 'create table if not exists sales(date date,cid varchar(10),pid varchar(20),qty int,MRP int)'
q5 = 'create table if not exists VIP_custmer(cid varchar(10) primary key, cname varchar(20),contact BIGINT,email_id varchar(30))'
mycur.execute(q0)
mycur.execute(q01)
mycur.execute(q02)
mycur.execute(q03)
mycur.execute(q1)
mycur.execute(q2)
mycur.execute(q3)
mycur.execute(q4)
mycur.execute(q5)
mycon.commit()
print("BACKEND IS SUCCESSFULLY CREATED")
