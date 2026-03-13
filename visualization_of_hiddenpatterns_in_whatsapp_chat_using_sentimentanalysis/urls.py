"""visualization_of_hiddenpatterns_in_whatsapp_chat_using_sentimentanalysis URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings
from django.contrib import admin
from django.urls import path
from django.conf.urls.static import static
# from django.contrib import admin
# from django.urls import path
from users import views as usr
from visualization_of_hiddenpatterns_in_whatsapp_chat_using_sentimentanalysis import views as mainView
from admins import views as admins
# from visualization_of_hiddenpatterns_in_whatsapp_chat_using_sentimentanalysis import views as mainview

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", mainView.index, name="index"),
    path("index", mainView.index, name="index"),
    path("adminlogin", mainView.AdminLogin, name="adminLogin"),
    path("UserLogin", mainView.UserLogin, name="UserLogin"),
    # path('AdminHome', mainView.adminhome, name='AdminHome'),

    # admin views
    path("AdminLoginCheck", admins.AdminLoginCheck, name="AdminLoginCheck"),
    path('userList', admins.RegisterUsersView, name='userList'),
    path('ActivUsers', admins.ActivaUsers, name='activate_users'),
    path('DeleteUsers', admins.DeleteUsers, name='delete_users'),
    path('adminHome',admins.adminHome,name="adminHome"),

     #userurls
    path('UserRegisterForm', usr.userRegister, name='UserRegisterForm'),
    path("UserLoginCheck", usr.UserLoginCheck, name="UserLoginCheck"),
    path("userHome", usr.userHome, name="userHome"),  # removed extra space in name
    path('logout/', usr.userLogout, name='logout'),
    path("prediction", usr.upload_file, name="prediction"),
    path("training/", usr.training, name="training"),
    path("index", mainView.index , name="index"),
    # path("accuracy/", usr.accuracy, name="accuracy"),
    
   

  

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


