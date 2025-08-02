import csv
def rani_banglore_belagavi():
    f=open(r'D:\python\project\train\seatarr.csv','a')
    f1=csv.writer(f)

    f1.writerow(['Rani Channama 12 start'])
    rani_seat=[[chr(65+i)+str(j) for j in range(11)] for i in range(11)]
    f1.writerows(rani_seat)
    print(rani_seat)
    f1.writerow(['Rani Channama 12 end'])
    f.close()
def jan():
    f=open(r'D:\python\project\train\seatarr.csv','a')
    f1=csv.writer(f)

    f1.writerow(['Jan Shatapdi 23 start'])
    jan_seat=[[chr(65+i)+str(j) for j in range(11)] for i in range(11)]
    f1.writerows(jan_seat)
    print(jan_seat)
    f1.writerow(['Jan Shatapdi 23 end'])
    f.close()
def rani_belagavi_banglore():
    f=open(r'D:\python\project\train\seatarr.csv','a')
    f1=csv.writer(f)

    f1.writerow(['Rani Channama 21 start'])
    rani_seat=[[chr(65+i)+str(j) for j in range(11)] for i in range(11)]
    f1.writerows(rani_seat)
    print(rani_seat)
    f1.writerow(['Rani Channama 21 end'])
    f.close()
rani_banglore_belagavi()
rani_belagavi_banglore()
jan()




