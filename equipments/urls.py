from django.urls import path
from . import views

urlpatterns = [
    path('', views.main, name='main'), 
    path('equipments/', views.equipments, name='equipments'),
    path('equipments/details/<int:id>', views.details, name='details'),
    path('equipments/add/', views.add, name='add'),
    path('equipments/add/addrecord/', views.addrecord, name='addrecord'),
    path('equipments/delete/<int:id>', views.delete, name='delete'),
    path('equipments/update/<int:id>', views.update, name='update'),
    path('equipments/update/updaterecord/<int:id>', views.updaterecord, name='updaterecord'),
]
