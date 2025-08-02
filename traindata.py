import csv
f=open(r'D:\python\project\train\traindata.csv','w')
f1=csv.writer(f)
f1.writerow(['name','age','IRTC NUMBER','EMAIL','PHN'])
f.close()