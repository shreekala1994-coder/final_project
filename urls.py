"""
URL configuration for college_task project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.conf import settings
from django.conf.urls.static import static
from e_commerce import views


urlpatterns = [
    path('admin/', admin.site.urls),
    # path('',include('e_commerce.urls')),

    path('',views.home_page,name="home_page"),
    path("register_page",views.register_page,name="register_page"),
    path("login_page",views.login_page,name="login_page"),
    path("admin_home",views.admin_home,name="admin_home"),
    path("customer_home",views.customer_home,name="customer_home"),

    path("add_category_page",views.add_category_page,name="add_category_page"),
    path("add_category",views.add_category,name="add_category"),
    path("login_page",views.login_page,name="login_page"),
    path("login",views.login,name="login"),
    path("logout",views.logout,name="logout"),    

    path("create_user",views.create_user,name="create_user"),
    path("profile",views.profile,name="profile"),
    path("edit_customer/<int:userId>",views.edit_customer,name="edit_customer"),
    path("update_customer/<int:userId>",views.update_customer,name="update_customer"),
    path("change_password",views.change_password,name="change_password"),
    path("add_product_page",views.add_product_page,name="add_product_page"),
    path("add_product",views.add_product,name="add_product"),

    path("customer_details",views.customer_details,name="customer_details"),
    path("Delete_customer/<int:userId>",views.Delete_customer,name="Delete_customer"),
    path("Display_product_details",views.Display_product_details,name="Display_product_details"),
    path("Edit_product_page/<int:pk>",views.Edit_product_page,name="Edit_product_page"),
    path("Edit_product_details/<int:pk>",views.Edit_product_details,name="Edit_product_details"),
    path("Show_product_details",views.Show_product_details,name="Show_product_details"),
    path("Delete_product/<int:pk>",views.Delete_product,name="Delete_product"),

    path("Edit_category/<int:pk>",views.Edit_category,name="Edit_category"),
    path("Edit_category_function/<int:pk>",views.Edit_category_function,name="Edit_category_function"),
    path("Delete_category/<int:pk>",views.Delete_category,name="Delete_category"),
    # path("collections",views.collections,name="collections"),


    path('add/<int:id>/', views.add_to_cart, name='add_cart'),
    path('cart/', views.cart_view, name='cart'),
    path('increase/<int:id>/', views.increase_qty, name='increase'),
    path('decrease/<int:id>/', views.decrease_qty, name='decrease'),
    path('remove/<int:id>/', views.remove_item, name='remove'),
    path('buy/<int:id>/', views.buy_now, name='buy_now'),
    path('view_product_detail/<int:id>/', views.view_product_detail, name='view_product_detail'),
    path('checkout/', views.checkout, name='checkout'),
    path('buy/<int:id>/', views.buy_product, name='buy_product'),
    path('category/<int:id>/', views.category_filter, name='category_filter'),
    path('purchase/<int:id>/', views.purchase_view, name='purchase_view'),
    path('purchase/product/<int:id>/', views.purchase_product, name='purchase_product'),
    path('purchase/cart/<int:id>/', views.purchase_cart, name='purchase_cart'),

]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
