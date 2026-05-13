import mysql.connector

__cnx = None
def get_sql_connection():

    global __cnx
    if __cnx is None :

        __cnx = mysql.connector.connect(user='root', password= 'Shibil@887',
                                  host ='127.0.0.1',
                                  database = 'Grocery_Store')
    
    return __cnx
    
