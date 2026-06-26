from tkinter import messagebox
import pymysql

def connect_database():
    global mycursor,conn
    try:
        conn = pymysql.connect(host="localhost",user="root",password="5452")
        mycursor = conn.cursor()
    except:
        messagebox.showerror("Error","Something went wrong, Please open mysql app before running again..")

    mycursor.execute('CREATE DATABASE IF NOT EXISTS employee_data')
    mycursor.execute('USE employee_data')
    mycursor.execute('CREATE TABLE IF NOT EXISTS data (Id VARCHAR(20), Name VARCHAR(50), Phone VARCHAR(15), Role VARCHAR(50),'
                     'Gender VARCHAR(20), Salary DECIMAL(10,2))')
    # Login users table
    mycursor.execute('CREATE TABLE IF NOT EXISTS users (username VARCHAR(50) UNIQUE,password VARCHAR(100))')
    # Default admin account
    mycursor.execute('INSERT IGNORE INTO users(username,password) VALUES("vandan","12345")')
    conn.commit()

def authenticate(username,password):
    mycursor.execute('SELECT * FROM users WHERE username=%s AND password=%s',(username, password))
    return mycursor.fetchone() is not None

def insert(id,name,phone,role,gender,salary):
    mycursor.execute('INSERT INTO data VALUES (%s,%s,%s,%s,%s,%s)',(id,name,phone,role,gender,salary))
    conn.commit()

def id_exists(id):
    mycursor.execute('SELECT COUNT(*) FROM data WHERE Id=%s',id)
    result=mycursor.fetchone()
    return result[0]>0

def fetch_employees():
    mycursor.execute('SELECT * FROM data')
    result=mycursor.fetchall()
    return result

def update(id,new_name,new_phone,new_role,new_gender,new_salary):
    mycursor.execute('UPDATE data SET name=%s,phone=%s,role=%s,gender=%s,salary=%s WHERE Id=%s',(new_name,new_phone,new_role,new_gender,new_salary,id))
    conn.commit()

def delete(id):
    mycursor.execute('DELETE FROM data WHERE Id=%s',id)
    conn.commit()

def search(option,value):
    mycursor.execute(f'SELECT * FROM data WHERE {option}=%s',value)
    result=mycursor.fetchall()
    return result

def deleteall_records():
    mycursor.execute('TRUNCATE TABLE data')
    conn.commit()


connect_database()