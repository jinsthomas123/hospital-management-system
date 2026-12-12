"""hms URL Configuration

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
from django.contrib import admin
from django.urls import path
from hospitalapp import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('adminnavbar/', views.adminnavbar),
    path('adddepartment/', views.adddepartment),
    path('insertdepartment/',views.insertdepartment),
    path('viewdepartment/',views.viewdepartment),
    path('removedepartment/<int:id>/', views.removedepartment),
    path('removedoctor/<int:id>/',views.removedoctor),
    path('removenurse/<int:id>/', views.removenurse),
    path('adddoctor/', views.adddoctor),
    path('insertdoctor/', views.insertdoctor),
    path('viewdoctor/', views.viewdoctor),
    path('addnurse/',views.addnurse),
    path('viewnurse/', views.viewnurse),
    path('insertnurse/', views.insertnurse),
    path('publicnavbar/',views.publicnavbar),
    path('patientregister/', views.addpatient),
    path('insertpatient/', views.insertpatient),
    path('viewpatient/', views.viewpatient),
    path('removepatient/<int:id>/', views.removepatient),
    path('patientnavbar/',views.patientnavbar),
    path('departmentview/',views.departmentview),
    path('viewdoctors/<int:id>/',views.viewdoctors),
    path('addbookings/<int:id>/', views.addbookings),
    path('insertbookings/<int:id>/', views.insertbookings),
    path('viewbookings/',views.viewbookings),
    path('bookingdetails/<int:id>/', views.bookingdetails),
    path('addreview/<int:id>/', views.addreview),
    path('insertreview/', views.insertreview),
    path('viewreviews/', views.viewreviews),
    path('addcomplaint/<int:id>/', views.addcomplaint),
    path('insertcomplaint/', views.insertcomplaint),
    path('viewcomplaints/', views.viewcomplaints),
    path('insertlogin/',views.insertlogin),
    path('login/', views.login),
    path('login_post/', views.login_post),
    path('adminhome/',views.adminhome),
    path('doctorhome/',views.doctorhome),
    path('patienthome/',views.patienthome),
    path('admindashboard/',views.admindashboard),
    path('addpatient/',views.addpatient),
    path('home/',views.home),
    path('about/',views.about),
    path('contact/',views.contact),
]
if settings.DEBUG:
  urlpatterns+=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)

