def newacc():
    import csv
    import random
    fr=open(r'D:\python\project\train\traindata.csv','r')
    r=csv.reader(fr)
    read=list(r)[1::]
   
    
    f=open(r'D:\python\project\train\traindata.csv','a+')
    f1=csv.writer(f)  
    name=input('enter your name:')
    age=int(input('enter your age:'))
    ir=random.randint(10000,50000)
    if age<18:
        print('not eligilble for creating a IRTC account')
        return
    
    email=input('enter your email:')
    for i in range(1,len(read)):
        if email in read[i]:
            print('This email is alredy exist.')
            print('please login ')
            c=input('do you want to login y/n:')
            if c.lower()=='y':
                pass
            return
    phn=input('enter your phone number:')
    for i in range(1,len(read)):
        if phn in read[i]:
            print('This phone number is alredy exist.')
            return
    if len(phn)!=10:
        print('hey you idiot...\n phone number have extactlly 10 digit')
        return    
    f1.writerow([name,age,ir,email,phn])
    print()
    print(f'{name} your IRTC Account is successfully created')
    print(f'Enjoy your every journey with us')
  
    f.close()
    fr.close()
   
def login():
    import csv
    fl=open(r'D:\python\project\train\traindata.csv','r')
    r=csv.reader(fl)
    data=list(r)[1::]
    print(data)
    email=input('enter your regitred email:')
    irtc=int(input('enter your Irtc number'))
    for i in range(1,len(data),2):
        if email==data[i][3]:
            print('login succefuul')
            import book
            book.book_seat()
            
            
            break
    else:
        print('email not exist \n Please create account')
        c=input('You want to create an account y/n:')
        if c.lower()=='y':
            newacc()
        
    fl.close()


