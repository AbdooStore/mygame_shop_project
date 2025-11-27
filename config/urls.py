"""
URL configuration for config project.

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
from django.urls import path, include
from django.views.generic import TemplateView
from . import views   # استيراد دوال views.py من نفس المجلد

urlpatterns = [
    path('api/user/data/', views.get_user_data, name='get_user_data'),
    path('accounts/', include('django.contrib.auth.urls')),

]

urlpatterns = [
    # لوحة الأدمن
    path('admin/', admin.site.urls),

    # الصفحة الرئيسية
    path('', TemplateView.as_view(template_name='تجربة.html'), name='home'),

    # مسارات الـ API
    path('api/user/data/', views.get_user_data, name='get_user_data'),
   # path('api/user/add-points/', views.add_points_view, name='add_points_api'),

    # تسجيل الدخول بجوجل
    path('accounts/', include('allauth.urls')),
]


from django.urls import path
from . import views

urlpatterns = [
    path('services1/', views.services1, name='services1'),
    path('services2/', views.services2, name='services2'),
    path('support1/', views.support1, name='support1'),
    path('company1/', views.company1, name='company1'),
]
