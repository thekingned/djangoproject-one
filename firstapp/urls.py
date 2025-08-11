from django.urls import path, include
from . import views

urlpatterns = [
    path(route='', view=views.index, name='index'),
    path(route='about/', view=views.about, name='about'),
    path(route='date/', view=views.get_date, name='get_date'),
]