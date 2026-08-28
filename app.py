import csv
from datetime import date
from pathlib import Path



class wallet:
    def __init__(self,name,balance):
        self.name = name
        data = [name,balance,date.today(),None] 
        header2 = ["Name","Type","Total Limit"]



        transaction_path = Path("transactions.csv")
        if not transaction_path.exists():
            header = ["Name","Money","Date","Type"]
            with open("transactions.csv",'w',newline="") as trans:
                writer = csv.writer(trans)
                writer.writerow(header)

        with open("transactions.csv",'a',newline="") as trans:
            writer = csv.writer(trans)
            writer.writerow(data)

        types_path = Path("types.csv")
        if not types_path.exists():
            with open("types.csv",'w',newline="") as types:
                writer = csv.writer(types)
                writer.writerow(header2)
             

    def addExpenses(self,money,type,date):
        data = [self.name,-money,date,type]
        with open("transactions.csv",'a',newline="") as trans:
            writer = csv.writer(trans)
            writer.writerow(data)

    def addIncome(self,money,date):
        data = [self.name,money,date,None]
        with open("transactions.csv",'a',newline="") as trans:
            writer = csv.writer(trans)
            writer.writerow(data)

    def addType(self,Type,TotalLimit):
        data = [self.name,Type,TotalLimit]
        with open("types.csv",'a',newline="") as types:
                    writer = csv.writer(types)
                    writer.writerow(data)

    def checkbalance(self):
        sum=0
        with open("transactions.csv",'r') as trans:
              reader = csv.reader(trans)
              for i in reader:
                   if i[0] == self.name:
                        sum += int(i[1])
        print(sum)

    def checkspending(self,type,startdate,enddate):
         sum=0
         with open("transactions.csv",'r')as trans:
              reader = csv.reader(trans)
              for i in reader:
                   if i[0] == self.name and i[3] == type:
                        date = i[2].split('-')
                        startdate = startdate.split('-')
                        enddate = enddate.split('-')
                        if date>=startdate and date<=enddate:
                             sum += int(i[1])
         return -sum

    def checkspendingleft(self):
         with open("types.csv",'r') as types:
              reader = csv.reader(types)
              next(reader)
              for i in reader:
                   print(f"Money left for {i[1]} = {int(i[2])-int(test.checkspending(type=i[1]))}")

test = wallet("dhruv",3000)
while True:
     print("""(leave any to use default values)1 add expenses \n2 check balance \n3 ceck spendings \n4 add Type \n5 add income \n6 check spending left of each type \n7 exit""")
     cmd = int(input("-: "))
     if cmd == 1:
          money = int(input("money: "))
          type = input("type: ")
          time = input("date(xxxx-xx-xx): ")
          if money=="":
               print("money cant be empty")
               continue
          if type=="":
               type="other"
          if time=="":
               time=date.today()
          test.addExpenses(money,type,time)
     elif cmd == 2:
          test.checkbalance()
     elif cmd == 3:
          startdate = input("start date: ")
          enddate = input("end date: ")
          type = input("type: ")
          if startdate == "":
               startdate=str(date.today())[:8]+"01"
          if enddate == "":
               enddate=str(date.today())
          test.checkspending(type,startdate,enddate)
     elif cmd == 4:
          type = input("enter type: ")
          typelimit = input("enter a limit: ")
          test.addType(type,typelimit)
     elif cmd == 5:
          money = input("Money: ")
          time = input("date: ")
          if money=="":
               print("money cant be emty")
               continue
          if time=="":
               time=date.today()
          test.addIncome(money,time)
     elif cmd == 6:
          test.checkspendingleft()
     elif cmd == 7:
         break
     else:
          print("invalid")