from django.shortcuts import render
from django.http import HttpResponse
from app.models import *
# Create your views here.
def insert_topic(request):
    if (request.method=="POST"):
        tn=request.POST['tn']
        LTO=Topic.objects.get_or_create(topic_name=tn)
        if LTO[1]:
            return HttpResponse('topic obj created')
        else:
            return HttpResponse('topic obj present')
        

    return render(request,'insert_topic.html')




def insert_webpage(request):
    if request.method=="POST":
        tn=request.POST['tn']
        na=request.POST['na']
        ur=request.POST['ur']
        em=request.POST['em']

        LTO=Topic.objects.filter(topic_name=tn)
        if LTO[0]:
            TO=LTO[0]
            TWO=Webpage.objects.get_or_create(topic_name=TO,name=na,url=ur,email=em)
            if TWO[1]:
                return HttpResponse('webpage obj created')
            
            else:
                return HttpResponse('webpage obj already present')
    ATO=Topic.objects.all()
    d={'ATO':ATO}
    return render(request,'insert_webpage.html',d)    


def select_multiple(request):

    if request.method=="POST":
        LTN=request.POST.getlist('LTN')
        EWQS=Webpage.objects.none()
        for TN in LTN:
            EWQS=EWQS | Webpage.objects.filter(topic_name=TN)
        d1={'EWQS':EWQS} 
        return render(request,"display_webpage.html",d1)   

    ATO=Topic.objects.all()
    d={'ATO':ATO}
    return render(request,'select_multiple_topic.html',d) 




def select_multiple_webpage(request):
    if request.method=='POST':
        LWN=request.POST.getlist('LWN')
        EAQS=Webpage.objects.none()
        for WN in LWN:
            EAQS=EAQS|AccessRecord.objects.filter(name=WN)
        d1={'EAQS':EAQS}
        return render(request,"display_access.html",d1)    
    AWO=Webpage.objects.all()
    d={'AWO':AWO}
    return render(request,'select_multiple_webpage.html',d)


def insert_access(request):
    if request.method=="POST":
        name=request.POST['na']   #actually we get id here
        author= request.POST['author']
        date=request.POST['da']
        LWO=Webpage.objects.filter(id=name)
        if LWO[0]:
            WO=LWO[0]
            TAO=AccessRecord.objects.get_or_create(name=WO,author=author,date=date)
            if TAO[1]:
                return HttpResponse('Access obj created')
            return HttpResponse("Access obj present")
    AWO=Webpage.objects.all()
    d={'AWO':AWO}
    return render(request,'insert_access.html',d)