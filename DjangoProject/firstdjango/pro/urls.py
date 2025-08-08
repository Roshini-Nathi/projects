from django.urls import path
from.import views
urlpatterns = [
    path("",views.home,name="display"),
    path("index/",views.index,name="diplay_1")
]