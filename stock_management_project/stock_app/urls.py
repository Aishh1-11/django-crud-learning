from django.urls import path
from stock_app import views

urlpatterns = [

    path("add_stock/", views.add_stock, name="add_stock"),
    path("save_stock/", views.save_stock, name="save_stock"),
    path("add_sale/",views.add_sale, name = "add_sale"),
    path("save_sale/",views.save_sale, name = "save_sale"),

]