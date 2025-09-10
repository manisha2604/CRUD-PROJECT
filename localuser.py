#user functionality
#user can buy ticket , cancel ticket, etc
import mysql.connector
con = mysql.connector.connect(host = "localhost",
                              username = "root",
                              passwd = "bhanu@123",
                              database = "bookmyshow")

cur = con.cursor()
def book_ticket():
    movie = input("enter movie name :")
    date = input("enter date (yyyy-mm-dd) ")
    query = "select * from movies where title = %s "
    data = (movie,)
    cur.execute(query,data)
    record = cur.fetchone()
    movie_id = record[0]
    price = record[4]
    total_seat = record[5]
    query = "select * from booking_availability where \
        movie_id = %s and booking_date = %s "
    data = (movie_id , date)
    cur.execute(query,data)
    records = cur.fetchall()
    print(records)
    if records :
        sum = 0
        for i in records :
            sum = sum + i[4]
        remain = total_seat - sum
        print("Total seat Available : ",remain)   
    else :
        remain = total_seat
        print("Total seat Available : ",remain)
    num = int(input("how many :"))
    if num > remain:
        print("not enough seat")
    else:
        print("total price :",price*num)
        choice = input("do u want to continue type 'y':")
        if choice == 'y':
           query = "insert into booking_availability(movie_id,\
               booking_date, total_seats,seats_booked)\
            values (%s,%s,%s,%s) "
           data = (movie_id,date,total_seat,num)
           cur.execute(query,data)
           con.commit()

           print("ticket booked")
    
           

        else:
           pass
    
 
def display_movies():
    query = "select * from movies"
    cur.execute(query)
    data = cur.fetchall()
    for i in data :
        print(i)


def user_dashboard():
    print("*"*10,"-"*20,"*"*10)
    print("*"*10,"Welcome User","*"*10)
    print("*"*10,"-"*20,"*"*10)
    while True :
        print("enter 1 for display movies detail ")
        print("enter 2 for book a ticket ")
        print("enter 3 for cancel a ticket ")
        print("enter 4 --for read data ")
        print("enter 5 for exit ")
        choice = int(input("enter ur choice:"))
        if  choice == 1:
            display_movies()
        elif choice == 2:
            book_ticket()
        elif  choice == 3:
            cancel_ticket()
        elif choice == 4:
            pass
        elif choice == 5 :
            break
