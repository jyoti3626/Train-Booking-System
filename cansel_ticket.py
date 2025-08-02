def cansel():
    import csv
    #seat arranngment data
    seat=open(r'D:\python\project\train\seatarr.csv','r+')
    seat_f1=csv.reader(seat)
    seat_f2=list(seat_f1)
    seat_f3=csv.writer(seat)
    print(seat_f2)
    
    #TRAIN AVAILBLE DATA
    traintime_f=open(r'D:\python\project\train\train_time.csv','r+')
    traintime_f1=csv.reader(traintime_f)
    traintime_f2=list(traintime_f1)[1::]
    print(traintime_f2)
    
    
    tn=input('enter train name:')
    train_no=input('enter train number:')
    name=input('enter your name:')
    phone=int(input('enter your phone number:'))
    
    if tn=='Rani Channama 12':
        passenger_frani=open(r'D:\python\project\train\passenger_Ranichannama12.csv','r')
        passenger_f12=csv.reader(passenger_frani)
        detail_rani12=list(passenger_f12)
        #print(detail)
        passenger_frani.close()
    elif tn=='Rani Channama 21':
        passenger_frani=open(r'D:\python\project\train\passenger_Ranichannama21.csv','r')
        passenger_f21=csv.reader(passenger_frani)
        detail_rani21=list(passenger_f21)
        #print(detail)
        passenger_frani.close()
    elif tn=='Jan Shatapdi 23':
        passenger_fjan=open(r'D:\python\project\train\passenger_janshatapti23.csv','r')
        passenger_f23=csv.reader(passenger_fjan)
        detail_jan23=list(passenger_f23)
        #print(detail)
        passenger_fjan.close()
    
    
    #TO FIND SPECIFIC TARIN
    for i in range (len(traintime_f2)):
        if tn==traintime_f2[i][2]:
            if traintime_f2[i][3]==train_no:
                print(25*' ',tn)
                print(25*' ',train_no)
                print(10*' ','from--->',traintime_f2[i][0], 10*' ','to--->',traintime_f2[i][1])
                print(10*' ','START_TIME',traintime_f2[i][4],10*' ','REPORTING_TIME',traintime_f2[i][5])
                
                
                break
            else:
                print('invalide train number')
    else:
        print('train not found')
      
    #FINDING THE SEATS OF THAR SPECIFIC TRAIN
    seat_no=input('enter your no:')
    ts,te=0,0
    for i  in range(len(seat_f2)):
        if len(seat_f2[i])!=0:
            if seat_f2[i][0]==(tn+' start'):
                
                ts=i
            if seat_f2[i][0]==(tn+' end'):
                
                te=i
            
    #print(ts,te)
    cansel_seat=seat_f2[ts+1:te]
    
    
    
    #FINDING THAT SPECIFIC TRAIN SEAT

    for i in range(ts+1,te):
        if len(seat_f2[i])!=0:
            #FINDING TRAIN SEAT
            #IF THE TRAIN SEAT IS NOT PREENT IN SEAT ARRNMGENT MEANS THE SEAT IS BOOKED
            #WE CAN CANSEL THE SEAT WHICH BOOKED
            if seat_no not in seat_f2[i] and seat_f2[i][0][0]==seat_no[0]:
                    
                    #THAT SEAT NUMBER IS '_' THEN REPLACED IT WITH ACTAUL SEAT
                    #print(seat_f2[i][int(seat_no[-1])])
                    if seat_f2[i][int(seat_no[-1])]=='_':
                                            
                                
                                            seat_f2[i][int(seat_no[-1])]=seat_no
                                            
                                            f2=open(r'D:\python\project\train\seatarr.csv', mode='w', newline='')
                                            writer = csv.writer(f2)
                                            writer.writerows(seat_f2)
                                            break
                   
                            
                    
                        
                    
    else:
        print('this seat is not booked')
                
cansel()

    
