from django.shortcuts import render,redirect
from django.contrib import messages
from users.models import UserRegistrationModel

def adminHome(request):
    return render(request, 'admins/adminHome.html')

    
# Create your views here.
def AdminLoginCheck(request):
    if request.method == 'POST':
        usrid = request.POST.get('adminUsername')
        pswd = request.POST.get('adminPassword')
        print("User ID is = ", usrid)
        if usrid == 'admin' and pswd == 'admin':
            return render(request, 'admins/adminHome.html')

        else:
            messages.success(request, 'Please Check Your Login Details')
    return render(request, 'adminLoginForm.html', {})



def RegisterUsersView(request):
    data = UserRegistrationModel.objects.all()
    return render(request, 'admins/userList.html', context={'data': data})




def ActivaUsers(request):
    if request.method == 'GET':
        user_id = request.GET.get('id')
        
        if user_id:  # Ensure user_id is not None
            status = 'activated'
            print("Activating user with ID =", user_id)
            UserRegistrationModel.objects.filter(id=user_id).update(status=status)
            data = UserRegistrationModel.objects.all()
            return render(request, 'admins/userList.html', context={'data': data})
    else:
        data = UserRegistrationModel.objects.all()
        return render(request, 'admins/userList.html', context={'data': data})

       
def DeleteUsers(request):
    if request.method == 'GET':
        user_id = request.GET.get('id')
        
        if user_id:  # Ensure user_id is not None
            status = 'waiting'
            print("Activating user with ID =", user_id)
            UserRegistrationModel.objects.filter(id=user_id).update(status=status)
            data = UserRegistrationModel.objects.all()
            return render(request, 'admins/userList.html', context={'data': data})
    else:
        data = UserRegistrationModel.objects.all()
        return render(request, 'admins/userList.html', context={'data': data})