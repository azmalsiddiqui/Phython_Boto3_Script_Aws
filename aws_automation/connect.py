import pymysql

conn = pymysql.connect(
    host='mydb-instance.c8bo6iei0fz0.us-east-1.rds.amazonaws.com',
    user='admin',
    password='MyPassword123!',
    port=3306
)

print("Connected successfully!")

with conn.cursor() as cursor:
    cursor.execute("SHOW DATABASES")
    for row in cursor.fetchall():
        print(row)

conn.close()