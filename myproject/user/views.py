from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import *
from datetime import datetime

# Create your views here.
def index(request):
    data=tblcategory.objects.all().order_by("-id")[0:24]
    pdata=tblproduct.objects.all().order_by("-id")[0:24]
    d={"cat":data,"products":pdata}

       
    return render(request,"index.html",d)
def about(request):
        return render(request,"about.html")

def team(request):
      return render(request,"team.html")

def gallery(request):
      data=tblgallery.objects.all()
      d={"gal":data}
      return render(request,"gallery.html",d)

def category(request):
      return render(request,"category.html")

def services(request):
      return render(request,"services.html")
def product(request):
      cdata=tblcategory.objects.all().order_by("-id")
      pdata=tblproduct.objects.all().order_by("-id")
      d={"categories":cdata,"products":pdata}
      return render(request,"product.html",d)

def login(request):
      if request.method=="POST":
            email=request.POST.get("email")
            password=request.POST.get("passwd")
            x=tblregister.objects.all().filter(email=email,password=password)
            if x.count()==1:
                  request.session["name"]=str(x[0].name)
                  request.session["userpic"]=str(x[0].picture)
                  request.session["email"]=email
                  return HttpResponse("<script>alert('you are login successfully')</script>")
            else:
                  return HttpResponse("<script>alert('Your Email id or password is incorrect..');location.href='/login/'</script>")
            
            
      return render(request,"login.html")
  
    
def profile(request):
      return render(request,"profile.html")
def registration(request):
      if request.method=="POST":
            name=request.POST.get("uname")
            email=request.POST.get("uemail")
            mobile=request.POST.get("umob")
            address=request.POST.get("uaddresh")
            pincode=request.POST.get("upin")
            landmark=request.POST.get("umark")
            filename=request.FILES["upic"]
            tblregister(name=name,email=email,mobile=mobile,address=address,pincode=pincode,landmark=landmark,picture=filename,regdate=datetime.now().date().save)
            
         
      return render(request,"registration.html")
def cart(request):
      return render(request,"cart.html")
def orders(request):
      return render(request,"orders.html")
def contact(request):
      if request.method=="POST":
           Name=request.POST.get("name")
           Mobile=request.POST.get("mob")
           Email=request.POST.get("email")
           Message=request.POST.get("msg")
           tblcontact(name=Name,email=Email,mobile=Mobile,message=Message).save()
           return HttpResponse("<script>alert('Data saved successfully');location.href='/home/-'</scrip>")
          
      return render(request,"contact.html")
def details(request):
      return render(request,"datails")
def dashboard(request):
      return render(request,"dashboard.html")
def logout(request):
      user=request.session.get("email")
      if user:
            del request.session["email"]
            return redirect("/home/")

      return render(request,"logout.html")



  
    
  
    
  
    

        
