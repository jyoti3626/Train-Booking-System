import csv
f=open(r'D:\python\project\train\train_time.csv','a')
f1=csv.writer(f)
f1.writerow(['From','To','Train_name','Train_number','Arrival','Dispatched','fees'])
f1.writerows([['belagavi','banglore','Rani Channama 12',176422,'8.00AM','9.30PM',430]])
f1.writerows([['banglore','belagavi','Rani Channama 21',176445,'8.00AM','9.30PM',600]])
f1.writerows([['banglore','hubbali','Jan Shatapdi 23',176456,'8.00AM','9.30PM',800]])
f.close()