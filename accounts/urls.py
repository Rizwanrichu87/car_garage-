from django.urls import path
from .views import index, add_product,product_delete,product_edit,user_signup,login_user

urlpatterns = [
    path('hello/', index, name='hello'),
    path('add-product/',add_product,name='add-product'),
    path('delete-product/<int:pk>',product_delete,name='delete'),
    path('edit-product/<int:pk>',product_edit,name='edit'),
    path('login/',user_signup , name='login'),
    path('',login_user, name='login1')
]
