
from django.contrib import admin
from django.urls import path
from homeapp import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('page1/', views.page1, name='page1'),

    path('about/', views.about, name='about'),

    path('agentprofile/', views.agentprofile, name='agentprofile'),

    path('agents/', views.agents, name='agents'),

    path('blog/', views.blog, name='blog'),

    path('blogdetails/', views.blogdetails, name='blogdetails'),

    path('contact/', views.contact, name='contact'),

    path('index/', views.index, name='index'),

    path('privacy/', views.privacy, name='privacy'),

    path('properties/', views.properties, name='properties'),

    path('propertydetails/', views.propertydetails, name='propertydetails'),

    path('servicedetails/', views.servicedetails, name='servicedetails'),

    path('services/', views.services, name='services'),

    path('starter/', views.starter, name='starter'),

    path('terms/', views.terms, name='terms'),

]
