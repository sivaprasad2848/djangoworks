from django.shortcuts import render
from django.http import HttpResponse
from django.core.files.storage import FileSystemStorage
from .models import Gallery
# Create your views here.
def index(request):
    return render(request,'imageselector.html')
def upload_data(request):
    if request.method=="POST":
        file=request.FILES['filImage'] if 'filImage' in request.FILES else None
    if file:
        fs=FileSystemStorage()
        file=fs.save(file.name,file)
        title=request.POST['title']
        fileurl=fs.url(file)
        ga=Gallery(title=title,url_info=fileurl)
        ga.save()


        
    return HttpResponse("Working")
def gallery_load(request):
    data=Gallery.objects.all()
    return render(request,'imagegallery.html',{"image_data":data})
