from sql_connection import get_sql_connection


def get_all_products(connection):
    cursor = connection.cursor()

    query = ("SELECT Products.products_id,Products.name,Products.uom_id,Products.price,Uom.uom_name "
                " FROM Products "
                " INNER JOIN Uom "
                " ON Products.uom_id = Uom.uom_id")


    cursor.execute(query)
    response = []

    for (product_id,name,uom_id,price ,uom_name) in cursor:
           
        response.append(
             {
                 'product_id':product_id,
                 'name':name,
                 'uom_id':uom_id,
                 'price':price ,
                 'uom_name':uom_name
             }
            )




  
    return response

def insert_new_product(connection,Products):
    cursor = connection.cursor()

    query = ("INSERT INTO Products "
            "(name,uom_id,price ) "
            "VALUES (%s,%s,%s) "
            )
    
    data = (Products["name"],Products["uom_id"],Products["price"])
    cursor.execute(query,data)

    connection.commit()

    return cursor.lastrowid

def delete_product(connection,Products):
    cursor = connection.cursor()

    query = (" DELETE FROM Products"
             " WHERE products_id =" + str(Products))
    
    cursor.execute(query)

    connection.commit()




if __name__ == '__main__':

    connection = get_sql_connection()
    print(delete_product(connection,10 ))

