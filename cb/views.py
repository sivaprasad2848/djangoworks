from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Mycontact

# Create your views here.
def contact_create(request):
    return render(request,'cb_create.html')
def contact_index(request,msg_type=None):
    msg=None
    if msg_type==1:
        msg="Contact Inserted"
    if msg_type==2:
        msg="Contact Deleted"
    if msg_type==3:
        msg="Contact Updated"
    contacts=Mycontact.objects.all()
    return render(request,'cb_index.html',{"contact_data":contacts,"message":msg})
def contact_delete(request,id):
    contact = Mycontact.objects.get(id=id)
    contact.delete()
    return redirect("/cb/index/2")
def contact_edit(request,id):
    contact = Mycontact.objects.get(id=id)
    #print(contact)
    return render(request,'cb_edit.html',{'contact_data':contact})
def contact_update(request):
    id=request.POST['txtId']
    contact = Mycontact.objects.get(id=id)
    if request.method == "POST":
        contact.name = request.POST['txtName']
        contact.email = request.POST['txtEmail']
        contact.mobile = request.POST['txtMobile']
        contact.save()
        return redirect('/cb/index/3')
def contact_insert(request):
    if(request.method=="POST"):
        name=request.POST.get("txtName")
        email=request.POST.get("txtEmail")
        mobile=request.POST.get("txtMobile")
        c=Mycontact(name=name,email=email,mobile=mobile)
        c.save()
    return redirect('/cb/index/1')

