from dbconnection1 import db,cur

    
def view_product():
    
    cur.execute("select * from product")
    print("\nID        Name    Price          Stock")
    print("-" * 45)

    for row in cur.fetchall():
        print("{:<5} {:<15} {:<10} {:<15}".format(row[0], row[1], row[2], row[3]))

def place_order():
    product_id = int(input("Enter product ID: "))
    quantity = int(input("Enter quantity: "))

    cur.execute("SELECT stock, price FROM product WHERE product_id=%s", (product_id,))
    result = cur.fetchone()

    if result:
        stock, price = result

        if stock >= quantity:
            total = price * quantity

            
            

            cur.execute(
                "INSERT INTO orders (product_id, quantity, total_price) VALUES (%s, %s, %s)",
                (product_id, quantity, total)
            )

            cur.execute(
                "UPDATE product SET stock = stock - %s WHERE product_id=%s",
                (quantity, product_id)
            )

            db.commit()
            print("Order placed successfully!")
        else:
            print("Out of stock ")
    else:
        print("Product not found")
                                    
                               




    