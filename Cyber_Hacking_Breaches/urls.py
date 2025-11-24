"""Cyber_Hacking_Breaches URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/2.0/topics/http/urls/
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
from django.urls import path, re_path
from django.contrib import admin
from Cyber_Admins import views as admin_view
from Cyber_Users import views as user_view

urlpatterns = [
    path('admin/', admin.site.urls),

    re_path(r'^$', user_view.user_login, name='user_login'),
    re_path(r'^user_register/$', user_view.user_register, name='user_register'),
    re_path(r'^user_adddata/$', user_view.user_adddata, name='user_adddata'),
    re_path(r'^user_page/$', user_view.user_page, name='user_page'),
    re_path(r'^malware/$', user_view.malware, name='malware'),
    re_path(r'^unmalware/$', user_view.unmalware, name='unmalware'),
    re_path(r'^breaches_analysis/$', user_view.breaches_analysis, name='breaches_analysis'),
    re_path(r'chart_page/(?P<chart_type>\w+)', user_view.chart_page, name="chart_page"),

    re_path(r'^admin_login/$', admin_view.admin_login, name='admin_login'),
    re_path(r'^user_details/$', admin_view.user_details, name='user_details'),
    re_path(r'^admin_analysis/$', admin_view.admin_analysis, name='admin_analysis'),
    re_path(r'achart_page/(?P<achart_type>\w+)', admin_view.achart_page, name="achart_page"),
]

