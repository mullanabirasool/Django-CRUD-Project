from django.contrib import admin
from django.urls import path
from crudApp import views
urlpatterns = [
   path('read/',views.retrive),
   path('create/',views.create),
   path('update/<id>',views.update),
   path('delete/<id>',views.delete),
]
