import csv
print('WEL-COME'.center(100))
seat=open(r'D:\python\project\train\seatarr.csv','r+')
seat_f1=csv.reader(seat)
seat_f2=list(seat_f1)
seat_f3=csv.writer(seat)
print(seat_f2)

tn=input('enter a tarin name you selected')
ts,te=0,0
a=tn
print(a,type(a))
    #finding the train
for i  in range(len(seat_f2)):
        if len(seat_f2[i])!=0:
            if seat_f2[i][0]==a:
                ts=i
            if seat_f2[i][0]==(tn+' end'):
                te=i
            
print(ts,te)