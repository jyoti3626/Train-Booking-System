class bank:
    user={'chandana':[50000,101],'abhisekh':[40000,705],'abc':[70000,908]}
    @classmethod
    def deposit(cls):
        cls.name=input('enter your name:')
        if cls.name in cls.user:
            cls.amm=int(input('enter ammount:'))
            cls.user[cls.name][0]+=cls.amm
            print('your ammount succefully added',cls.user[cls.name][0])
        else:
            print('you dont have account in this bank')
    def withdrow(cls):
        cls.name=input('enter your name:')
        if cls.name in cls.user:
            cls.pin=int(input('enter your pin number:'))
            if cls.user[cls.name][1]==cls.pin:
                cls.amm=int(input('enter ammount:'))
                if cls.amm<=cls.user[cls.name][0]:
                    cls.user[cls.name][0]-=cls.amm
                    print('your succefullywithdro the ammount \n your balance is now:',cls.user[cls.name][0])
                else:
                    print('your dont have that much money ')
            else:
                print('invalid pin number')
        else:
            print('you dont have account in this bank')
    def balance(cls):
        cls.name=input('enter your name:')
        if cls.name in cls.user:
            cls.pin=int(input('enter your pin number:'))
            if cls.user[cls.name][1]==cls.pin:
                print(cls.user[cls.name][0])
            else:
                print('invalid pin number')
        else:
            print('you dont have account in this bank')
    @classmethod
    def inter(cls):
        inter=20
        
def fun():
    c=input('withdrow/deposit/balance')
    if c=='withdrow':
        obj=bank()
        obj.withdrow()
    elif c=='deposit':
        obj=bank()
        obj.deposit()
    elif c=='balance':
        obj=bank()
        obj.balance()
    else:
        print('you are waste idete')
    choice=input('do you want to contine yes/no')
    if choice=='yes':
        fun()
    else:
        print('thank you for visit our bank')
            
fun()
def logout():
    pass
