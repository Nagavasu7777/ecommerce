from dbconnection1 import db,cur


def add_product():

    name = input("enter name :--")
    price = int(input("enter price:--"))
    stock = int(input("enter stock :--"))

    cur.execute(
      " insert into product(name,price,stock) values (%s,%s,%s)",
      (name,price,stock)
       
)  
    db.commit()
    print("product added successfully")