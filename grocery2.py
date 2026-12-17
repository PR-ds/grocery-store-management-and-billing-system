print('-'*133)
print('\t\t\tGROCERY STORE MANAGEMENT SYSTEM\t\t\t')
print('\t\t\t\tWELCOME TO SR STORE\t\t\t\t')
print('-'*133)
from datetime import datetime
import mysql.connector
c1=mysql.connector.connect(host='localhost',user='root',passwd='')
c2=c1.cursor()
#c2.execute('create database grocery')
c2.execute('use grocery')
#c2.execute('create table products(p_id int,p_name varchar(40),p_price float,p_stock int)')
#c2.execute('create table brand (p_id int,brand_name varchar(50),b_id int)')
#c2.execute('create table customer (cust_id int,cust_name varchar(50),cust_contact int)')
#c2.execute('create table billing(p_id int,b_name varchar(30),p_name varchar(50),p_prince float,total float,cust_id int)')
#c2.execute('alter table customer add  p_id  int')
#c2.execute('alter table products modify p_stock varchar(10)')
#c2.execute('alter table customer add primary key (cust_id)')
#c2.execute('alter table products add p_quantity varchar(10)')
#c2.execute('create table stocks (brand varchar(30),category varchar(30),stock int)')
#c2.execute('alter table brand modify  b_id varchar(10)')
#c2.execute('alter table customer add purchase_history float')
while True:
    print('1.to add product')
    print('2.to add customer details')
    print('3.to update brand ')
    print('4.to update stock')
    print('5.to update  product')
    print('6.to update customer details')
    print('7.to search for products')
    print('8.to search for cust_details')
    print('9.to view avialable products') 
    print('10.to search for brand"s stock')
    print('11.to delete  product ')
    print('12.to delete  brand')
    print('13.to delete  customer details')
    print('14.go for billing')
    print('15.exit shopping')
    print('\n')
    ch=int(input('enter your choice :'))
    if ch==1:
        def addproduct():
            while True:
                print('\n')
                a=int(input('enter p_id :'))
                b=input('enter product :')
                c=input('enter brand:')
                d=float(input('enter p_price :'))
                e=input('enter p_quantity :')
                c2.execute('insert into products values({},"{}","{}",{},"{}")'.format(a,b,c,d,e))
                print('*'*121)
                c2.execute('select * from products')
                x=c2.fetchall()
                for i in x:
                    print(i)
                print('*'*121)
                ch=input('do you want to continue(y/n):')
                print('\n')
                if ch=='n' or ch=='N':
                    break
        addproduct()       
    elif ch==2:
        def addcustomer():
            while True:
                print('\n')
                a=input('enter customer id:')
                b=input('enter customer name :')
                c=int(input('enter customer contact no:'))
                d=int(input('enter 0(zero) for new customer:'))
                c2.execute('insert into customer values("{}","{}",{},{})'.format(a,b,c,d))
                print('*'*121)
                c2.execute('select * from customer')
                x=c2.fetchall()
                for i in x:
                    print(i)
                print('*'*121)
                ch=input('do you want to continue(y/n):')
                print('\n')
                if ch=='N' or ch=='n':
                    break
        addcustomer()
    elif ch==4:
        def addstock():
            while True:
                print('\n')
                a=input('enter the brand:')
                b=int(input('enter  the stock for the  brand:'))
                c2.execute('update stocks set stock={} where brand = "{}"'.format(b,a))
                print('*'*121)
                c2.execute('select * from stocks')
                x=c2.fetchall()
                for i in x:
                    print(i)
                print('*'*121)
                ch=input('do you want ot continue(y/n):')
                print('\n')
                if ch=='n' or ch=='N':
                    break
        addstock()
    elif ch==5:
        def updateproduct():
            print('\n')
            print('*'*121)
            c2.execute('select * from products')
            x=c2.fetchall()
            for i in x:
                print(i)
            print('*'*121)
            while True:
                print('\n')
                print('1.update product id')
                print('2.update product ')
                print('3.update product price')
                print('4.update product quantity')
                print('\t')
                ch=int(input('enter your choice to update:'))
                print('\n')
                if ch==1:
                    a=int(input('enter product"s new product id:'))
                    b=int(input('enter product"s old priduct id:'))
                    c2.execute('select * from products')
                    f=c2.fetchall()
                    for i in f:
                        if i[0] == b:
                            pass
                    else:
                        print('id not found')
                    c2.execute('update products set p_id = {} where p_id={}'.format(a,b))
                    print('*'*121)
                    c2.execute('select * from products where p_id ={}'.format(a))
                    x=c2.fetchall()
                    for i in x:
                        print(i[0])
                    print('*'*121)
                    ch=input('do you want to continue(y/n):')
                    print('\n')
                    if ch=='n' or ch=='N':
                        break
                elif ch==2:
                    a=input('enter new product :')
                    b=input('enter old product :')
                    f=c2.fetchall()
                    for i in f:
                        if i[0] == b:
                            pass
                    else:
                        print('product not found')
                    c2.execute('update products set product = "{}" where product="{}"'.format(a,b))
                    print('*'*121)
                    c2.execute('select * from products where product ="{}"'.format(a))
                    x=c2.fetchall()
                    for i in x:
                        print(i)
                    print('*'*121)
                    ch=input('do you want to coninue(y/n):')
                    print('\n')
                    if ch=='n' or ch=='N':
                        break
                elif ch==3:
                    a=float(input('enter product"s new price:'))
                    b=float(input('enter product"s old price :'))
                    c=int(input('enter product id :'))
                    f=c2.fetchall()
                    for i in f:
                        if i[0] == b:
                            pass
                    else:
                        print('id not found')
                    c2.execute('update products set p_price = {} where p_price={} and p_id ={}'.format(a,b,c))
                    print('*'*121)
                    c2.execute('select * from products where p_price={} and product ="{}"'.format(a,c))
                    x=c2.fetchall()
                    for i in x:
                        print(i)
                    print('*'*121)
                    print('\n')
                    ch=input('do you want to continue(y/n):')
                    if ch=='n' or ch=='N':
                        break
                elif ch==4:
                    a=input('enter product"s new quantity:')
                    b=input('enter product"s old quantity:')
                    c=input('enter product :')
                    c2.execute('update products set p_quantity = "{}" where p_quantity="{}" and product="{}"'.format(a,b,c))
                    print('*'*121)
                    c2.execute('select * from products where p_quantity ="{}" and product="{}"'.format(a,c))
                    x=c2.fetchall()
                    for i in x:
                       print(i)
                    print('*'*121)
                    ch=input('do you want to still update(y/n):')
                    print('\n')
                    if ch=='n' or ch=='N':
                        break
                    print('\n')
        updateproduct()
    elif ch==6:
        def updatecustomer():
            print('*'*121)
            c2.execute('select * from customer')
            x=c2.fetchall()
            for i in x:
                print(i)
            print('*'*121)
            while True:
                print('\n')
                print('1.to update customer id')
                print('2.t update customer name')
                print('3.to update customer contact number')
                print('\t')
                ch=int(input('enter your choice to update:'))
                if ch==1:
                    a=input('enter customer new id:')
                    b=input('enter customer old id:')
                    f=c2.fetchall()
                    for i in f:
                        if i[0] == b:
                            pass
                    else:
                        print('id not found')
                    c2.execute('update customer set cust_id = "{}" where cust_id ="{}"'.format(a,b))
                    print('*'*121)
                    c2.execute('select * from customer where cust_id = "{}"'.format(a))
                    x=c2.fetchall()
                    for i in x:
                        print(i)
                    print('*'*121)
                    print('\n')
                    ch=input('do you want continue updating customer details(y/n):')
                    if ch=='n' or ch=='N':
                        break
                elif ch==2:
                    print('\n')
                    a=input('enter customer new name :')
                    b=input('enter customer old name:')
                    f=c2.fetchall()
                    for i in f:
                        if i[0] == b:
                            pass
                    else:
                        print('name not found')
                    c2.execute('update customer set cust_name ="{}" where cust_name ="{}"'.format(a,b))
                    print('*'*121)
                    c2.execute('select * from customer where cust_name="{}"'.format(a))
                    x=c2.fetchall()
                    for i in x:
                        print(i)
                    print('*'*121)
                    ch=input('do you want continue updating customer details(y/n):')
                    if ch=='n' or ch=='N':
                        break
                elif ch==3:
                    print('\n')
                    a=int(input('enter customer new contact number:'))
                    b=input('enter customer name:')
                    f=c2.fetchall()
                    for i in f:
                        if i[0] == b:
                            pass
                    else:
                        print('name not found')
                    c2.execute('update customer set cust_contact = {} where cust_name="{}"'.format(a,b))
                    print('*'*121)
                    c2.execute('select * from customer where cust_name="{}"'.format(b))
                    x=c2.fetchall()
                    for i in x:
                        print(i)
                    print('*'*121)
                    ch=input('do you want continue updating customer details(y/n):')
                    if ch=='n' or ch=='N':
                        break
        updatecustomer()
    elif ch==7:
        def searchproduct():
            while True:
                print('\n')
                ch=input('do you know product  id(y/n):')
                if ch=='y' or ch=='Y':
                    a=int(input('enter product id:'))
                    print('*'*121)
                    c2.execute('select * from products where p_id={}'.format(a))
                    x=c2.fetchall()
                    print('\n')
                    for i in x:
                        print(i)
                    print('*'*121)
                    if i not in x:
                        print('PRODUCT OUT OF STOCK')
                        print('\n')
                    else:
                        print('PRODUCT FOUND')
                        print('\n')
                    ch=input('do you want to continue(y/n):')
                    print('\n')
                    if ch=='n' or ch=='N':
                        break
                else:
                    print('\n')
                    b=input('enter product name:')
                    print('*'*121)
                    v=c2.execute('select * from products where product= "{}"'.format(b))
                    x=c2.fetchall()
                    print('\n')
                    for i in x:
                        print(i)
                    print('*'*121)
                    if i not in x:
                        print('PRODUCT OUT OF STOCK')
                        print('\n')
                    else:
                        print('PRODUCT FOUND')
                        print('\n')
                        ch=input('do you want to continue(y/n):')
                        print('\n')
                        if ch=='n' or ch=='N':
                            break
        searchproduct()
    elif ch==8:
        def searchcustomer():
             while True:
                print('\n')
                ch=input('do you know customer id(y/n):')
                if ch=='y' or ch=='Y':
                    a=input('enter customer id:')
                    print('*'*121)
                    c2.execute('select * from customer where cust_id="{}"'.format(a))
                    print('\n')
                    x=c2.fetchall()
                    print('\n')
                    for i in x:
                        print(i)
                    print('*'*121)
                    if i not in x:
                        print('CUSTOMER DETIALS NOT FOUND ')
                        print('\n')
                    else:
                        print('CUSTOMER DETAILS FOUND')
                        print('\n')
                    ch=input('do you want to continue(y/n):')
                    print('\n')
                    if ch=='n' or ch=='N':
                        break
                else:
                    b=input('enter customer name:')
                    print('*'*121)
                    c2.execute('select * from customer where cust_name = "{}"'.format(b))
                    x=c2.fetchall()
                    print('\n')
                    for i in x:
                        print(i)
                    print('*'*121)
                    if i not in x:
                        print('CUSTOMER DETIALS NOT FOUND')
                        print('\n')
                    else:
                        print('CUSTOMER DETAILS FOUND')
                        print('\n')
                    ch=input('do you want to continue(y/n):')
                    print('\n')
                    if ch=='n' or ch=='N':
                             break
        searchcustomer()
    elif ch==9:
        def viewproduct():
            while True:
                print('\n')
                print('*'*121)
                c2.execute('select brand_name,product from brand group by brand_name')
                x=c2.fetchall()
                for i in x:
                    print(i)
                print('*'*121)
                ch=input('do you want to continue(y/n):')
                if ch=='n' or ch=='N':
                    break
        viewproduct()
    elif ch==10:
        def brand_stock():
            while True:
                print('\n')
                print('1.to see particular brand stock')
                print('2.to see all brand stock')
                ch=int(input('enter your opinion to see stock:'))
                if ch==1:
                    print('\n')
                    a=input('enter brand name to see stock:')
                    print('*'*121)
                    c2.execute('select * from stocks where brand = "{}"'.format(a))
                    x=c2.fetchall()
                    for i in x:
                        print(i)
                    print('*'*121)
                else:
                    print('\n')
                    print('*'*121)
                    c2.execute('select * from stocks')
                    x=c2.fetchall()
                    for i in x:
                        print(i)
                    print('*'*121)
                ch=input('do you want to view again(y/n):')
                print('\n')
                if ch=='n' or ch=='N':
                    break
        brand_stock()
    elif ch==11:
        def deleteproduct():
            print('*'*121)
            c2.execute('select product from products')
            x=c2.fetchall()
            for i in x:
                print(i)
            print('*'*121)
            while True:
                print('\n')
                a=input('enter the product to be deleted :')
                c2.execute('delete from products where product = "{}" '.format(a))
                print('*'*121)
                c2.execute('select * from products ')
                x=c2.fetchall()
                for i in x:
                    print(i)
                print('*'*121)
                ch=input('do you want to delete another product(y/n):')
                print('\n')
                if ch=='n' or ch=='N':
                    break
        deleteproduct()
    elif ch==12:
        def deletebrand():
            print('*'*121)
            c2.execute('select brand_name from brand')
            x=c2.fetchall()
            for i in x:
                print(i)
            print('*'*121)
            while True:
                a=input('enter the brand to be deleted :')
                print('*'*121)
                c2.execute('delete from brand where brand_name ="{}"'.format(a))
                x=c2.fetchall()
                for i in x:
                    print(i)
                    print('deleted successfully........')
                print('*'*121)
                ch=input('do you want to delete another brand(y/n):')
                print('\n')
                if ch=='n' or ch=='N':
                    break
        deletebrand()
    elif ch==13:
        def deletecustomer():
            print('*'*121)
            c2.execute('select cust_name from customer')
            x=c2.fetchall()
            for i in x:
                print(i)
            print('*'*121)
            while True:
                ch=input('do you know customer id(y/n):')
                if ch=='y' or ch=='Y':
                    a=input('enter customer id:')
                    print('*'*121)
                    c2.execute('delete from customer where cust_id = "{}"'.format(a))
                    x=c2.fetchall()
                    for i in x:
                        print(i)
                        print('deleted successfully.......')
                    print('*'*121)
                else:
                    a=input('enter customer name:')
                    print('*'*121)
                    c2.execute('delete from customer where cust_name = "{}"'.format(a))
                    x=c2.fetchall()
                    for i in x:
                        print(i)
                        print('deleted successfully....')
                    print('*'*121)
                    ch=input('do you want to delete another customer detail(y/n):')
                    print('\n')
                    if ch=='n' or ch=='N':
                        break
        deletecustomer()
    elif ch==14:
        def billing():
            print('*'*121)
            print('\t\t\t\t\tSR STORE\t\t\t\t\t')
            print('*'*121)
            c=datetime.now()
            current_time=c.strftime('%H:%M%S')
            print('date:',c,'\t\t\t\t\t\t', 'time  :',current_time )
            
            h=input('enter customer id:')
            print('\n')
            x=0
            n=int(input('enter no of products:'))
            for i in range(0,n):
                m=int(input('enter s.no:'))
                a=input('enter product:')
                b=input('enter quantity:')
                c=float(input('enter product"s price:'))
                x+=c
                print('\n')
            print('*'*121)
            print('TOTAL PRICE:',x)
            print('*'*121)
            print('*'*121)
            print('HAVE A NICE DAY!!!')
        billing()
        break
    elif ch==15:
        def end():
            print('THANK YOU !! COME AGAIN!!')
        end()
c1.commit()
c1.close()
            
