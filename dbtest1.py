import mysql.connector as mysql

cn=mysql.connect(database="avd1",user="root",
                 password="root",host="localhost",port="3306")
c=cn.cursor()
cmd='''create table employee(empno integer primary key,
ebame varchar(20),job varchar(10),sal float)'''
c.execute(cmd)
print("table created")