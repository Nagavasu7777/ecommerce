import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    database="ecommerce",
    password="Vasu@5351"
)

cur = db.cursor()
print("db connection successful")


cur.execute("""
CREATE TABLE IF NOT EXISTS product(
    product_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(50) NOT NULL,
    price DECIMAL(10,2),
    stock INT NOT NULL
)
""")


cur.execute("""
CREATE TABLE IF NOT EXISTS orders(
    order_id INT AUTO_INCREMENT PRIMARY KEY,
    product_id INT,
    quantity INT,
    total_price DECIMAL(10,2)
)
""")

print("Tables created successfully")