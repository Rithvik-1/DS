import mysql.connector
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="12345678"
    )
print(mydb)

mycursor = mydb.cursor()
mycursor.execute("insert into test1.test_table values (3425, 'rithvik' , 234 ,345.65 , 'krish')")
mycursor.execute("insert into test1.test_table values (3425, 'rithvik' , 234 ,345.65 , 'krish')")
mycursor.execute("insert into test1.test_table values (3425, 'rithvik' , 234 ,345.65 , 'krish')")
mycursor.execute("insert into test1.test_table values (3425, 'rithvik' , 234 ,345.65 , 'krish')")
mycursor.execute("insert into test1.test_table values (3425, 'rithvik' , 234 ,345.65 , 'krish')")
mycursor.execute("insert into test1.test_table values (3425, 'rithvik' , 234 ,345.65 , 'krish')")
mycursor.execute("insert into test1.test_table values (3425, 'rithvik' , 234 ,345.65 , 'krish')")
mycursor.execute("insert into test1.test_table values (3425, 'rithvik' , 234 ,345.65 , 'krish')")
mycursor.execute("insert into test1.test_table values (3425, 'rithvik' , 234 ,345.65 , 'krish')")
mycursor.execute("insert into test1.test_table values (3425, 'rithvik' , 234 ,345.65 , 'krish')")
mydb.commit()
mydb.close()