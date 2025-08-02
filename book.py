from datetime import datetime
now=datetime.now().strftime('%d-%m-%y')
def book_seat():
    #seat arrangemet 
    import csv
    print('WEL-COME'.center(100))
    seat=open(r'D:\python\project\train\seatarr.csv','r+')
    seat_f1=csv.reader(seat)
    seat_f2=list(seat_f1)
    seat_f3=csv.writer(seat)
    print(seat_f2)
    #train timeing data
    traintime_f=open(r'D:\python\project\train\train_time.csv','r+')
    traintime_f1=csv.reader(traintime_f)
    traintime_f2=list(traintime_f1)[1::]
    print(traintime_f2)
    
    From=input('enter from location:')
    To=input('enter to location:')
    print()
    #for cheking the trains
    for i in range(len(traintime_f2)):
        if len(traintime_f2[i])!=0 and traintime_f2[i][0]==From and traintime_f2[i][1]==To:
            print(f'{traintime_f2[i][0]} to {traintime_f2[i][1]}\n train name :{traintime_f2[i][2]}   train number:{traintime_f2[i][3]} \n Arrival-time:{traintime_f2[i][4]}   Dispatched-time:{traintime_f2[i][5]}\n ticket fees is {traintime_f2[i][-1]}')
            break
    else:
        print(f'{From} to {To} Train not avaible ')
        return
    print()
    tn=input('enter a tarin name you selected:')
    ts,te=0,0
    print(tn+'  end')
    #finding the train
    for i  in range(len(seat_f2)):
        if len(seat_f2[i])!=0:
            if seat_f2[i][0]==(tn+' start'):
                
                ts=i
            if seat_f2[i][0]==(tn+' end'):
                
                te=i
            
    print(ts,te)
    for i  in range(len(traintime_f2)):
        
         if len(traintime_f2[i])!=0:
            
            if tn==traintime_f2[i][2]:
                #seating printing
                print('available seats are')
                for j in range(ts+1,te):
                    print(20*' ',end='')
                    for k in seat_f2[j]:
                        
                        print(k,end='  ')
                    print()
                name=input('enter your name:')
                age=int(input('enter your age:'))
                phone=int(input('enter your phone number'))
                gender=input('enter your gender:')
                book_seat=input('enter seat:')
                print()
                #deleteing the seat
                for ia in range(ts+1,te):
                    if book_seat in seat_f2[ia]:
                        print('hi')
                        ind=seat_f2[ia].index(book_seat)
                        seat_f2[ia][ind]='_'
                        f2=open(r'D:\python\project\train\seatarr.csv', mode='w', newline='')
                        writer = csv.writer(f2)
                        writer.writerows(seat_f2)

                        f2.close()
                        
                        
                #print(seat_f2)
                
                
                        print(f'pay ticket fees {traintime_f2[i][-1]}:')
                        fee=int(input('pay:'))
                        if fee==int(traintime_f2[i][-1]):
                            print()
                            print('collect your ticket')
                            from docx import Document
                            doc = Document()
                            doc.add_heading('train ticket ')
                            doc.add_paragraph(f' your ticket iS confirmed.\n NAME:{name} \n Age:{age} \n Gender:{gender}')
                            doc.add_paragraph(f'from:{From} -->time:{traintime_f2[i][4]} TO:{To} -->time:{traintime_f2[i][5]}')
                            doc.add_paragraph(f' your seat number is {book_seat}')
                            doc.add_paragraph(f'enjoy your juounry with {tn}')
                    
                            doc.save(r'D:\python\project\train\new_document1.docx')
                        
                        #train booking data
                            if tn=='Rani Channama 12':
                                passenger_f=open(r'D:\python\project\train\passenger_Ranichannama12.csv','a+')
                                passenger_f1=csv.writer(passenger_f)
                                detail=[name,age,phone,From,To,tn,traintime_f2[i][3],traintime_f2[i][4],traintime_f2[i][5],now,book_seat]
                                passenger_f1.writerow(detail)
                                passenger_f.close()
                            elif tn=='Rani Channama 21':
                                passenger_f=open(r'D:\python\project\train\passenger_Ranichannama21.csv','a+')
                                passenger_f1=csv.writer(passenger_f)
                                detail=[name,age,phone,From,To,tn,traintime_f2[i][3],traintime_f2[i][4],traintime_f2[i][5],now,book_seat]
                                passenger_f1.writerow(detail)
                                passenger_f.close()
                            elif tn=='Jan Shatapdi 23':
                                passenger_f=open(r'D:\python\project\train\passenger_janshatapti23.csv','a+')
                                passenger_f1=csv.writer(passenger_f)
                                detail=[name,age,phone,From,To,tn,traintime_f2[i][3],traintime_f2[i][4],traintime_f2[i][5],now,book_seat]
                                passenger_f1.writerow(detail)
                                passenger_f.close()
                                
                                
                                pass
                            break
                        
                        else:
                             print('pay exact amount')
                else:
                          print('this seat is not available')
                        
                        
                break
    else:
        print('this train is not availble')
                
            
book_seat()

