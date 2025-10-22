from django.urls import path
from .views import get_all, about, home, delete, update, get_data_by_id, create
urlpatterns = [
    path("home/", home, name= "home"),
    path("add-items/", create, name="add-items"),
    path("about/", about, name= "about"),
    path("get-all/", get_all, name="get-all"),
    path("items/<int:id>/", get_data_by_id, name= "get_data_by_id"),
    path("delete/<int:id>/", delete, name= "delete"),
    path("update/<int:id>/", update, name="update")
    
]
