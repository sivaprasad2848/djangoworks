from django.http import HttpResponse
from django.shortcuts import render
from test1.models import Contact
def home(request):
    return render(request,"home.html")
def aboutus(request):
    return render(request,"aboutus.html")
def contactus(request):
    return render(request,"contactus.html")
def projects(request):
    projects=[(1,'CMS','Content Management System Using Python'),
              (2,'LMS','Learning Management SYstem Using Python'),
              (3,'ECOMMERCE','e-Commerce Application using Python')]
    
    return render(request,"projects.html",{"project_data":projects})
def crud(request):
    return render(request,'crud.html')
def submitdata(request):
    if(request.method=="POST"):
        name=request.POST.get('txtName')
        email=request.POST.get('txtEmail')
        mobile=request.POST.get('txtMobile')
        subject=request.POST.get('txtSubject')
        msg=request.POST.get('txtMsg')
        #print(name+" "+email+" "+mobile+" "+msg) 
        contact=Contact(name=name,email=email,mobile=mobile,subject=subject,message=msg)
        contact.save()   
    return HttpResponse("Working")
def contacts(request):
    contacts=Contact.objects.all()
    for item in contacts:
        print(item)
    return render(request,'contacts.html',{"contact_data":contacts})