import csv
f=open(r'D:\python\project\train\passenger_Ranichannama12.csv','w')
f1=csv.writer(f)
f1.writerow(['name','age','phone_number','From','To','Train','Train_number','disptched_time','reaching_time','date','seat_number'])
f.close()

f=open(r'D:\python\project\train\passenger_Ranichannama21.csv','w')
f1=csv.writer(f)
f1.writerow(['name','age','phone_number','From','To','Train','Train_number','disptched_time','reaching_time','date','seat_number'])
f.close()

f=open(r'D:\python\project\train\passenger_janshatapti23.csv','w')
f1=csv.writer(f)
f1.writerow(['name','age','phone_number','From','To','Train','Train_number','disptched_time','reaching_time','date','seat_number'])
f.close()