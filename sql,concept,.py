
# june 1

# sql

# Types of SQL

'''
1. DBMS(mongodb,sqlite,no sql,file db,...etc)
2. RDBMS(mysql,msssql server,oracle,postgre sql,....etc)

table = entity
column = attribute
row = tuple

Basic analysis(and ,or,not,between,in,like)

WHERE clause is used to filter records. It tells SQL:
"Show me only the rows that match a specific condition."


Constraints are rules applied to table columns to ensure valid data is stored.
1. NOT NULL:A column cannot be empty.
2. UNIQUE:No duplicate values are allowed.
3. PRIMARY KEY:Uniquely identifies each row.
4. FOREIGN KEY:Creates a relationship between two tables.
5. CHECK:Checks a condition before inserting data.

'''

# INTERVIEW question.
'''
Difference between primary key and unique
primary key....unique and  not null,main use for row identification.
unique key .....usually one null allowed,Data validation

 Real-Life Example:

Primary Key = Citizenship Number
Every citizen has a unique citizenship number.
Citizen ID → PRIMARY KEY
It identifies exactly one person.

Unique = Email Address
A website may require each email to be unique.
Email → UNIQUE
It prevents duplicate emails but is not the main identifier of the table.

'''
# 
'''
Data types in sql:
    INTEGER  ....Whole numbers (no decimal point)
    REAL  .......Numbers with decimal points
    NUMERIC......Stores numbers and decides whether to keep them as integer or decimal
    TEXT   ......Stores characters, words, or sentences
    BLOB   ......Stores binary data such as images, videos, files
    ANY    ......Can store any type of value

'''

# Database has problem that mean concurrency or deadlock
'''
Yes. When many users access a database at the same time, problems like concurrency issues and deadlocks can occur.
suppose your bank account has:Balance = 1000 User A Reads balance:1000,want to withdraw 200
user B read balance 1000 ,want to withdraw 300
What can go wrong?
1000-200=800,user A saves last
1000-300=700,user B saves last
User A's update is lost.
This is called a Lost Update Problem.


How Databases Solve Concurrency?
Using Locks and Transactions.

Deadlock
A deadlock occurs when two transactions wait for each other forever.
Modern databases detect deadlocks automatically.
Example databases:

MySQL
PostgreSQL
Microsoft SQL Server

When a deadlock is detected:
Database chooses one transaction as a victim.
That transaction is rolled back.
The other transaction continues.

'''

# Deadlock vs concurrency.
'''

COMMIT   = Save
ROLLBACK = Undo

Concurrency	                                         Deadlock
 ----------------------------------------------------------------------------                                    
1.Multiple users access database simultaneously	    1.Transactions wait for each other
2.Normal behavior	                                2.Problem condition
3.Can cause lost updates	                        3.Can completely stop transactions
4.Solved using transactions and locks	            4.Solved by deadlock detection and rollbac

'''

# Rollback work
'''
ROLLBACK is used to undo changes made by a transaction before they are permanently saved to the database.

Suppose an account balance is 1000. The UPDATE changes it to 500, but ROLLBACK cancels the transaction and restores the balance back to 1000. Databases keep track of changes made during a transaction, so if an error occurs, a deadlock happens, or the user cancels the operation, ROLLBACK returns the database to its previous consistent state. Think of it like the Undo (Ctrl + Z) button for database transactions.

'''

# Concurrency how handled?
'''
 concurrency is handled using techniques like transactions, locking, and isolation levels. When a transaction starts, the database ensures that its operations are executed safely without interfering with other users. Locks are used to control access to data so that one user cannot wrongly overwrite another user’s changes. Isolation ensures each transaction behaves as if it is running alone. Finally, the database uses commit and rollback to make sure only correct and complete operations are saved, preventing issues like lost updates or inconsistent data.

'''

# Isolation
'''
Databases follow Isolation level, meaning:
Each transaction runs as if it is alone in the system.
'''

# How SQL is run  in database?
'''
this step work one by one.

FROM,WHERE,JOIN,GROUP BY,HAVING,SELECT,ORDER BY,LIMIT;

'''

# CRUD  operation is done.