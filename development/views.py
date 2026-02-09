import sqlite3

from django import views
from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'home.html')
def about(request):
    return render(request,'about.html')
def contact(request):
    return render(request,'contact.html')
def jobs(request):
    return render(request,'jobs.html')
def signin(request):
    return render(request, 'signin.html')
def signup(request):
    return render(request,'signup.html')
def findjob(request):
    return render(request,'findjob.html')
def signout(request):
    return render(request,'signin.html')
def postjob(request):
    return render(request,'postjob.html')
def  loadpwdpage(request):
    return render(request,"setting.html")
def  accountpage(request):
    return render(request,"deleteaccount.html")

#db conenctivity function
def   userregistration(request):
        fullName=request.POST['fnm']
        emailAdd = request.POST['email']
        phoneNo = request.POST['phn']
        password = request.POST['pwd']
        gender = request.POST['gen']
        city = request.POST['city']

        con = sqlite3.connect("db.sqlite3")
        operation = con.cursor()
        sql = "insert into signuptable values(?,?,?,?,?,?)"
        values = (fullName, emailAdd, phoneNo, password, gender, city)
        operation.execute(sql, values)
        con.commit()
        con.close()
        return render(request, "signup.html",{'msg': "account created successfully!!!! new just login"})


def postjobload(request):
    jobTitle = request.POST['job']
    jobDes = request.POST['des']
    payment = request.POST['pym']
    location = request.POST['loc']
    contact = request.POST['con']
    jobtype = request.POST['typ']

    con = sqlite3.connect("db.sqlite3")
    operation = con.cursor()
    sql = "insert into jobposttable values(?,?,?,?,?,?)"
    values = (jobTitle, jobDes, payment, location, contact, jobtype)
    operation.execute(sql, values)
    con.commit()
    con.close()
    return render(request, "userdashboard.html", {'msg': "Job Post successfully!!!!"})




def usersignin(request):
    emailAdd = request.POST['email']
    password = request.POST['pwd']
    con = sqlite3.connect("db.sqlite3")
    operation = con.cursor()
    sql = "select * from signuptable where emailAdd=? and password=?"
    values = (emailAdd, password)
    result = operation.execute(sql, values)
    if (result.fetchone()):
        return render(request, "userdashboard.html")
    return render(request, "signin.html", {'msg1': "invalid id/password"})

def passwordsetting(request):
    emailAdd = request.POST['email']
    oldpassword = request.POST['opwd']
    newpassword = request.POST['npwd']
    confirmnewpassword = request.POST['cnpwd']
    con = sqlite3.connect("db.sqlite3")
    operation = con.cursor()
    sql = "select *  from signuptable where emailAdd=? and password=?"
    values = (emailAdd, oldpassword)
    result=operation.execute(sql, values)
    if(result.fetchone()):
        if(newpassword==confirmnewpassword):
            sql = "update signuptable set  password=? where emailAdd=?"
            values = (newpassword,emailAdd)
            operation.execute(sql, values)
            con.commit()
            return render(request, "signin.html")
        else:
            return render(request, "setting.html", {'msg2': "new password & confirm new password doesn match"})
    return render(request, "setting.html", {'msg1': "invalid id/old password"})


def deleteaccountcode(request):
    emailAdd = request.POST['uid']
    password = request.POST['pwd']
    con = sqlite3.connect("db.sqlite3")
    operation = con.cursor()
    sql = "select *  from signuptable where email=? and password=?"
    values = (emailAdd, password)
    result=operation.execute(sql, values)
    if(result.fetchone()):
        sql = "delete from signuptable where email=? and password=?"
        values = (emailAdd, password)
        operation.execute(sql, values)
        con.commit()
        return render(request, "home.html")
    return render(request, "deleteaccount.html", {'msg1': "invalid id/password"})


def findjob(request):
    con = sqlite3.connect("db.sqlite3")
    operation = con.cursor()
    sql = "select * from jobposttable"
    operation.execute(sql)
    jobs = operation.fetchall()
    con.close()
    return render(request, "findjob.html", {'jobs': jobs})