#  admin functionality
# Create Update Delete Read (CRUD)
import mysql.connector
con = mysql.connector.connect(host = "localhost",
                              username = "root",
                              passwd = "bhanu@123",
                              database = "bookmyshow")

cur = con.cursor()




def insert_data():
    n = int(input("how many records do u want to insert:"))
    for i in range(n):
        title = input("enter title:")
        genre = input("enter genre:")
        release_date = input("enter date (yyyy-mm-dd):")
        ticket_price = float(input("enter price:"))
        seat_available = int(input("enter seat :"))
        data = (title,genre,release_date,ticket_price,
                seat_available)
        query = "insert into movies(title,genre,release_date,\
               ticket_price,seat_available) values \
               (%s,%s,%s,%s,%s) "
        cur.execute(query,data)
        con.commit()









def admin_dashboard():
    print("*"*10,"-"*20,"*"*10)
    print("*"*10,"Welcome Admin","*"*10)
    print("*"*10,"-"*20,"*"*10)
    while True :
        print("enter 1 for insert data ")
        print("enter 2 for update data ")
        print("enter 3 for delete data ")
        print("enter 4 for read data ")
        print("enter 5 for exit ")
        choice = int(input("enter ur choice:"))
        if  choice == 1:
            insert_data()
        elif choice == 2:
            update_data()
        elif  choice == 3:
            delete_data()
        elif choice == 4:
            read_data()
        elif choice == 5 :
            break
