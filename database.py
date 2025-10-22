import psycopg2
connect=psycopg2.connect(
    host='localhost',
    user='postgres',
    dbname='myduka2_db',
    port=5432,
    password='wawirabest8'
)
curr=connect.cursor()
##fetch products
##def fetch_products():
 #curr.execute("SELECT * FROM products;")
 #prods=curr.fetchall()
 #return prods
#products=fetch_products()
#print(products)
##fetch sales
##def fetch_sales():
#    curr.execute("select * from sales;")
 #   sales=curr.fetchall()
 #   return sales
#sales=fetch_sales()
#print(sales)

##fetch stock
#def fetch_stock():
#    curr.execute("select * from stock;")
#    stock=curr.fetchall()
#    return stock
#stock=fetch_stock()
#print(stock)

def fetch_table(table_name):
    curr.execute(f"select * from {table_name}")
    data=curr.fetchall()
    return data
products=fetch_table("products")
print(products)
sales=fetch_table("sales")
print(sales)
stock=fetch_table("stock")
print(stock)

def insert_products(values):
    query = "insert into products(name,buying_price,selling_price)values(%s,%s,%s);"
    curr.execute(query,values)
    connect.commit()
    
new_product=('rice',350,400)
insert_products(new_product)
products=fetch_table('products')
#print(products)    

def insert_sales(values):
    query = "insert into sales(pid,quantity,created_at)values(%s,%s,now());"
    curr.execute(query,values)
    connect.commit()
  
new_sale=(6,10)
insert_sales(new_sale)
sales=fetch_table('sales')
#print(sales)    

def insert_stock(values):
    query = "insert into stock(pid,stock_quantity)values(%s,%s);"
    curr.execute(query,values)
    connect.commit()   
new_stock=(6,50)
insert_stock(new_stock)
stock=fetch_table('stock')
#print(stock)    

def profit_profit():
    query="select p.name,p.id,sum((p.selling_price-p.buying_price)*quantity) as profit from products as p join sales as s on p.id=s.pid group by p.id,p.name;"
    curr.execute(query)
    profit=curr.fetchall()
    return profit
my_profit=profit_profit()
print(my_profit)

