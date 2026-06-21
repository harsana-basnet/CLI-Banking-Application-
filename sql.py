# jun 1
import sqlite3      # sqlite3 is builtin pyhton libraries lightweight database stored as a single .db file)
conn = sqlite3.connect('sql2.db')   #conn = the connection object — think of it as the "door" to your database
cursor = conn.cursor()  #conn opens the door; cursor does the actual work inside,act like a bridge.
try:
    cursor.execute('''
    create table customer(
            customer_id integer primary key autoincrement,
            first_name text not null,
            last_name text not null,
            email text not null,
            phone integer not null,
            address text
            )
    ''')
    print('Customer table created.')
except:
    print('Error:customer table already exists.')


# staff table
try:
    cursor.execute('''
    create table staff(
        staff_id integer primary key autoincrement,
		first_name text not null,
		last_name text not null,
		email text not null,
		phone integer not null,
		position text not null,
        year_of_experience integer not null
                )
               ''')

    print('staff table created.')
except:
        print('Error: Failed to create staff table.')




# -------------------------------------------------------------------
# june 2                                                            !
# -------------------------------------------------------------------




# syntax
# create table table_name(
#      column1 integer primary key,
#      column2 text,
#      column3 integer,
#      foreign key(column3) references table_name (column)
# );




# order table
try:
 cursor.execute('''
    create table orders(
        order_id integer primary key autoincrement,
        order_status text not null,
        order_date date not null,
        product_name text not null,
        product_price integer not null,
        quantity integer not null,
        customer_id integer,
        staff_id integer,
        foreign key(customer_id) references customer(customer_id)
        foreign key(staff_id) references staff(staff_id)
         )
        ''')
 print('order table created')
except:
 print('order table creation failed')

# staff data.
try:
    cursor.execute('''
    insert into staff (first_name, last_name, email, phone, position, year_of_experience)
    values
    ('Anita', 'Poudel', 'anita@bank.com', 9811111111, 'Manager', 10),
    ('Suresh','Basnet', 'suresh@bank.com',9822222222, 'Teller',   5),
    ('Puja',  'Gurung', 'puja@bank.com',  9833333333, 'Cashier',  3)
     ''')
    # to store data permanently into database table.
    conn.commit()
    print(" Staff data inserted.")
except:
    print(f'staff data insertion failed.')


# oreder data .
try:
    cursor.execute('''
    INSERT INTO orders (
    order_status,
    order_date,
    product_name,
    product_price,
    quantity,
    customer_id,
    staff_id
 )
 VALUES
 ('Pending', '2026-06-01', 'Laptop', 80000, 1, 1, 1),
 ('Delivered', '2026-06-02', 'Mouse', 800, 2, 2, 1),
 ('Shipped', '2026-06-02', 'Keyboard', 3500, 1, 3, 2),
 ('Cancelled', '2026-06-03', 'Monitor', 25000, 1, 1, 2);
 ''')
    conn.commit()           #conn.commit() is used to save the changes permanently in the database.
    print(" order data inserted.")
except:
    print(f'order data insertion failed.')


# show customer overall data.
try:
    cursor.execute('''
             select * from customer      
                   
            ''')
    data = cursor.fetchall()        #fetchall() retrieves all rows returned by the query.
    for row in data:
        print(row)
except:
    print('order data fetched fail.')

#show staff data ...
try:
    cursor.execute('''
            select * from staff

            ''')
    data = cursor.fetchall()
    for row in data:
        print(row)

except:
    print('staff data fetch failed!!!')

# show order data.
try:
    cursor.execute('''
               select * from order    
                   ''')
    
    data = cursor.fetchall()
    for row in data:
        print(row)

except:
    print('order data fetch failed...')


# june 3

# update and delete.

# syntax

# update table_name set column_name='value' where pk=key_value;
# select * from staff
# update staff set first_name = 'Ram' where staff_id = 1;

# update staff set last_name = 'Basnet' where staff_id = 2;
try:
    cursor.execute('''
           update staff set last_name = 'bomjom',email='ram@gmail.com',phone = 344567888  where staff_id = 1;   
                ''')
    
    print('staff data updated sucessfully')
    conn.commit()
except:
    print('staff data updated failed...')


# Delete
'''
drop=delete entire structure(table,database.)
delete=removes specific values or remove enntire data from a table
truncate=remove all data from a table.

'''
try:
    cursor.execute('''
        delete from staff where staff_id =5
    ''')
    print('staff data deleted successfully.')
    conn.commit()
except:
    print('staff data delete failed.')


# CRUD operation is done in above code.



# basis analysis.
'''
and,between,or,in,like

'''
# june 5.


# Like

'''
wildcards(%,_)
% = pattern ,or not exact word.
_=exact word.

'''
#  %
'''
Q,--find details from orders whose product name starts with letter R.
select * 
from orders where product_name like 'R%';

Q.find details from orders whose product name ends with letter d.

select *
from orders where product_name like '%d';


Q.find details of orders whose product name must have letter a

select *
from orders where product_name like '%a%';
'''

# __
'''
Q.find order details whose name must contain 6 letters.

select *
from orders where product_name like '_____p';

'''