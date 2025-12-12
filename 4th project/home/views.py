
from django.shortcuts import render
from .models import loginPage
# View to load index page
def index(request):
    return render(request, 'index.html'),
def loginpage(request):
    return render(request,'loginpage')

# ✅ Renamed the function to avoid name conflict
def loginPage(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        address = request.POST.get('address')
        phone = request.POST.get('phone')
        password = request.POST.get('password')

        # Create and save the object
        obj = loginPage()
        obj.name=name
        obj.email=email
        obj.address=address
        obj.phonenumber=phone
        obj.password=password
        obj.save()

        return render(request, "index.html")  # Redirect or render success page
    else:
        return render(request, "Login.html")  # GET request shows login page

 