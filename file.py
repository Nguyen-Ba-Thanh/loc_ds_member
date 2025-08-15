# test1=open("test","a")
# test1.write("\nHello 1")
# test1.close

# test2=open("test","r")
# # print(test2.readlines())
# for text in test2.readlines():
#     text=text.replace("\n"," ")
#     print(text)


# with open("test1","a") as file:
    # file.write("nguyen ba thanh \n")

# with open("test1","r") as file:
#     file.seek(10)
#     print(file.read())

# import pandas as pd
# filename = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0101EN-SkillsNetwork/labs/Module%204/data/example1.txt"

# file1=open("file1.txt","a") 
# file1.write("Ho va ten: Nguyen Ba Thanh")
# file1.write("\n nam sinh: 2005")
# file1.close()
# with open("file1.txt","r") as file1:
#     with open("file2.txt","w") as file2:
#         for i in file1:
#             file2.write(i)

# with open("file2","a+") as file2:
#     file2.write("Nguyen Ba Thanh chim to va dai\n")
#     xem=file2.read()
#     if (not xem):
#         print("khong doc duoc gi")
#     else: print(f"doc dc nhu sau: {file2.read()}")
#     location=file2.tell()
#     print(" vi tri con tro hien tai:",location)

#     location=file2.seek(0)
#     print(" vi tri con tro hien tai:",location)
#     xem=file2.read()
#     if (not xem):
#         print("khong doc duoc gi")
#     else: print(f" doc dc nhu sau: {xem}")

# open('/Example2.txt', 'a')
# with open('/Example2.txt', 'r+') as testwritefile:
#     testwritefile.seek(0,0) #write at beginning of file
#     testwritefile.write("Line 1" + "\n")
#     testwritefile.write("Line 2" + "\n")
#     testwritefile.write("Line 3" + "\n")
#     testwritefile.write("Line 4" + "\n")
#     testwritefile.write("finished\n")
#     #Uncomment the line below
#     testwritefile.truncate()
#     testwritefile.seek(0,0)
#     print(testwritefile.read())

import numpy as np
from numpy import random as rd

with open("D:\\Tai Ve\\nguoi_noi_tieng_viet_nam.txt","r", encoding="utf-8-sig") as f:
    a= [line.strip() for line in f if line.strip() ]
hd=("yes","no")
def taoDsSV(dsHienTai,dsDaNghi):
    with open(dsHienTai,"w+",encoding="utf-8-sig") as dsHT:
        dsHT.write(" danh sach member va ngay tham gia\n")
        for i in range(20):
            date= f" {rd.randint(1,28)}-{rd.randint(1,12)}-{rd.randint(2020,2025)} "
            dsHT.write(f"{rd.randint(10000,99999)} - {rd.choice(a)} - {date} - {hd[rd.randint(0,2)]} \n")

    with open(dsDaNghi,"w+", encoding="utf-8-sig") as dsDN:
        dsDN.write(" danh sach member da nghi va ngay tham gia\n")
        for i in range(10):
            date= f" {rd.randint(1,28)}-{rd.randint(1,12)}-{rd.randint(2020,2025)} "
            dsDN.write(f"{rd.randint(10000,99999)} - {rd.choice(a)} - {date} - {hd[1]} \n")

dsHT="dsHienTai.txt"
dsDN="dsDaNghi.txt"
# taoDsSV(dsHT,dsDN)

def xoaNghi(dsHienTai,dsDaNghi):
    with open(dsHienTai,"r+",encoding="utf-8-sig")as dsHT:
        lines=dsHT.readlines()
        with open(dsDaNghi,"a+",encoding="utf-8-sig")as dsDN:
        
            dsXoa=[line for line in lines if ("no" in line)]
            dsHT.seek(1)
            for line in lines:
                if line in dsXoa:
                    dsDN.write(line)
                else: dsHT.write(line)

            dsHT.truncate()


                    
                

                
            # find=dsHT.readlines().index("no")
            # if find:
            #     del lines[find]

xoaNghi(dsHT,dsDN)
            