"""
URL configuration for Instant_Job project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.contrib import admin
from django.urls import path

from development import views

urlpatterns = [
    path('', views.home, name='home'), # default home route
    path("homelink",views.home),
    path("aboutlink",views.about),
    path("jobslink",views.jobs),
    path("contactlink", views.contact),
    path("signinlink",views.signin),
    path("signuplink", views.signup),
    path("findjoblink", views.findjob),
    path("postjoblink", views.postjob),
    path("signoutlink", views.signout),


    #db connectivity
    path("signupaction", views.userregistration),
    path("logincodeaction", views.usersignin),
    path("postjobaction", views.postjobload),
    path("settinglink", views.loadpwdpage),
    path("pwdchange", views.passwordsetting),
    path("accountlink", views.accountpage),
    path("delacc", views.deleteaccountcode),
    path("")

]

