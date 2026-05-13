from flask import Flask, request , jsonify
from flask_cors import cross_origin
import products
import uom
import json
from sql_connection import get_sql_connection

app = Flask(__name__)
connection = get_sql_connection()


@app.route('/getProducts', methods =['GET'])

def get_products():
    product = products.get_all_products(connection)
    response = jsonify(product)
    response.headers.add('Access-Control-Allow-Origin','*')
    return response


@app.route('/getUOM', methods =['GET'])
def get_uom():
    response = uom.get_uoms(connection)
    response = jsonify(response)
    response.headers.add('Access-Control-Allow-Origin','*')
    return response

@app.route('/delete_products', methods =['POST'])
def delete_products():
    return_id= products.delete_product(connection,request.form['Products'])
    response = jsonify({
        'Products': return_id
        })
    response.headers.add('Access-Control-Allow-Origin','*')
    return response


@app.route('/insertProduct', methods =['POST'])
@cross_origin()
def insert_product():
    request_payload = json.loads (request.form['data'])
    product_id = products.insert_new_product(connection,request_payload)
    response = jsonify({
        'Products': product_id
          })
    response.headers.add('Access-Control-Allow-Origin','*')
    return response


if __name__ == "__main__":
    print("something else")

    app.run(port=5000)
