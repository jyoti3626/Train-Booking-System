class train:
    import csv
    f=open(r'D:\python\project\train\traindata.csv','r')
    f1=csv.reader(f )
    f.close()
    @classmethod
    def newuser(cls):
        import account
        account.newacc()
    @classmethod
    def booking(cls):
        import book
        book.book_seat()
    @classmethod
    def login(cls):
        import account
        account.login()
    @classmethod
    def cansel(cls):
        import cansel_ticket
        cansel_ticket.cansel()
        
        
# obj=train()
# 
# obj.booking()
def fun():
    print('FOR CREATING THE NEW ACCCOUNT PRESS BUTTON 1\n FOR LOGIN PRESS BUTTON 3 \n FOR BOOKING THE SEAT PRESS BUTTON 2')
    print('FOR CANSELING THE SEAT PRESS BUTTON 4')
    choice=int(input('>>>'))
    if choice==1:
        obj=train()
        obj.newuser()
    elif choice==2:
        obj=train()
        obj.booking()
    elif choice==3:
        obj=train()
        obj.login()
    elif choice==4:
        obj=train()
        obj.cansel()
    else:
        print('no feature yet ')
    choice=input('Do you want to continue y/n:')
    if choice.lower()=='y':
        fun()
    elif choice.lower()=='n':
        return
    else:
        print('invalide input')
fun()