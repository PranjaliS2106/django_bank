from django.shortcuts import render
import datetime as dt
import time

def home(request):
    p=10000
    t=3
    r=8
    list1=calc1(p,t,r)
    si=list1[0]
    amount=list1[1]
    today=dt.datetime.now()
    maturity_data=calcdate(today)
    return render(request,'app1/index.html',{"param1":si,"param2":amount,"param3":p,"param4":str(maturity_data)})

def calc1(p,t,r):
    si=(p*t*r)/100
    amount=p+si
    return [si,amount,p]

def calcdate(today):
    return today+dt.timedelta(days=3*365)