from django.core.files.storage import FileSystemStorage
from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
# Admin
from laun_app.models import *


def logincode(request):
    try:
        Username=request.POST['textfield']
        Pwd=request.POST['textfield2']
        ob = login_table.objects.get(username=Username,password=Pwd)
        if ob.type == "admin":
            return HttpResponse('''<script> alert("Successfully login'd Admin");window.location="/admin_home"</script>''')
        else:
            return HttpResponse('''<script> alert("Successfully login'd Shop");window.location="/shop_home"</script>''')
    except:
        return HttpResponse('''<script> alert("Invalid login attempt");window.location="/"</script>''')


def logoutcode(request):
  return render(request,"ADMIN/login.html")

def shopregistercode(request):

        Name=request.POST['textfield']
        Photo=request.FILES['file']
        fs=FileSystemStorage()
        fsave=fs.save(Photo.name,Photo)
        Place=request.POST['textfield3']
        Post=request.POST['textfield4']
        Pin=request.POST['textfield5']
        Phone=request.POST['textfield6']
        Email=request.POST['textfield7']
        Username=request.POST['textfield8']
        Password=request.POST['textfield9']

        ob=login_table()
        ob.username=Username
        ob.password=Password
        ob.type='pending'
        ob.save()
        ob1=shop_table()
        ob1.name=Name
        ob1.photo=fsave
        ob1.place=Place
        ob1.post=Post
        ob1.pin=Pin
        ob1.phone=Phone
        ob1.email=Email
        ob1.LOGIN=ob
        ob1.save()

        return HttpResponse('''<script> alert("Shop Successfully Registerd");window.location="/"</script>''')




#def verifyshopcode(request):
 #   ob=shop_table.objects.all()
 #   return render(request,"ADMIN/verifying shop.html",{'val':ob})

def add_cloth(request):
    return render(request,"ADMIN/add cloth.html")


def admin_home(request):
    return render(request, "ADMIN/Admin homehtml.html")


def add_login(request):
    return render(request,"ADMIN/login.html")

def manage_cloth(request):
    ob = cloth_type_table.objects.all()
    return render(request,"ADMIN/manage cloth type.html", {'val': ob})

def register(request):
    return render(request,"ADMIN/Register.html")

def verify_shop(request):
    ob = shop_table.objects.all()
    return render(request, "ADMIN/verifying shop.html", {'val': ob})

def view_user(request):
    ob = user_table.objects.all()
    return render(request,"ADMIN/View user.html",{'val':ob})

def view_booking(request):
    ob = booking_table.objects.all()
    return render(request,"ADMIN/view booking.html",{'val':ob})

def complaints_replay(request):
    ob = complaint_table.objects.all()
    return render(request,"ADMIN/complaints and replay.html", {'val': ob})

def replay(request,id):
    request.session['cid']=id
    return render(request,"ADMIN/reply.html")

def sendreplay(request):
    replay=request.POST['textfield']
    ob=complaint_table.objects.get(id=request.session['id'])
    ob.replay=replay
    ob.save()
    return HttpResponse("")
#shop
def add_service(request):
    return render(request,"Shop/Add service.html")

def assign_deliveryboy(request):
    return render(request,"Shop/assign delivery boy.html")

def manage_service(request):
    return render(request,"Shop/manage service.html")

def shop_home(request):
    return render(request,"Shop/Shop home.html")

def update_status(request):
    return render(request,"Shop/update status.html")


def view_assigned_work(request):
    return render(request,"Shop/view assigned work.html")

def shopview_booking(request):
    return render(request,"Shop/View booking.html")

