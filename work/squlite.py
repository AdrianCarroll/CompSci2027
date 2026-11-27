import sqlite3
db_connection = sqlite3.connect("workdatabase.db")
cursor = db_connection.cursor()

createTable = '''create table if not exists users(
id integer primary key autoincrement,
name text not null,
email text not null,
age integer 
) STRICT'''

cursor.execute(createTable)
db_connection.commit()

addData = '''insert into users (name,email,age) values (?,?,?)'''
cursor.execute(addData,('John','john@mail.com',24))
db_connection.commit()
