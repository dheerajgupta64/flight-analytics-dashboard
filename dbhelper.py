import mysql.connector

class Db:
    def __init__(self):
        try:
            self.conn = mysql.connector.connect(  # Added .connect
                host='localhost',
                user='root',
                password='', 
                database='indigo'
            )
            self.mycursor = self.conn.cursor()    # Added self.
            print('Connection established!')
            
        except mysql.connector.Error as err:      # This tells you the EXACT error
            print(f"Error: {err}")

    def fetch_city_names(self):
        self.mycursor.execute("""
        SELECT DISTINCT(SOURCE) FROM FLIGHTS
        UNION
        SELECT DISTINCT(DESTINATION) FROM FLIGHTS;
        """)
        data = self.mycursor.fetchall()
        city=[]
        for item in data:
            city.append(item[0])
        
        return city
        print(city)

    def fetch_all_flights(self,source,destination):
        self.mycursor.execute("""
        SELECT Airline,Dep_time,Duration,Price FROM FLIGHTS 
        WHERE SOURCE = '{}' AND DESTINATION = '{}'
        """.format(source,destination))

        data = self.mycursor.fetchall()
        return data 
    
    def fetch_airline_frequency(self):
        
        airline=[]
        frequency=[]

        self.mycursor.execute("""
        SELECT Airline,COUNT(*) FROM flights GROUP BY Airline
        """)
        data = self.mycursor.fetchall()
        
        for i in data:
            airline.append(i[0])
            frequency.append(i[1])
        
        return airline,frequency
    
    def busy_airport(self):
        city = []
        no = []
        self.mycursor.execute("""
        SELECT SOURCE ,COUNT(*) FROM (SELECT SOURCE FROM FLIGHTS
                                        UNION ALL
                                        SELECT DESTINATION FROM FLIGHTS) T
        GROUP BY T.SOURCE ORDER BY COUNT(*) DESC
        """)
        data = self.mycursor.fetchall()

        for i in data:
            city.append(i[0])
            no.append(i[1])

        return city,no
    
    def daily_frequency(self):
        date = []
        no = []
        self.mycursor.execute("""
        select Date(Date_of_Journey),count(*) from flights
        group by Date(Date_of_Journey) order by count(*) desc
        """)
        data = self.mycursor.fetchall()

        for i in data:
            date.append(i[0])
            no.append(i[1])

        return date,no
