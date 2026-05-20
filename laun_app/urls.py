
from django.urls import path

from laun_app import views

urlpatterns = [



    path('add_cloth', views.add_cloth,name="add_cloth"),
    path('admin_home', views.admin_home, name="admin_home"),
    path('', views.add_login, name="add_login"),
    path('shopview_booking', views.shopview_booking, name="shopview_booking"),
    path('manage_cloth', views.manage_cloth, name="manage_cloth"),
    path('register', views.register, name="register"),
    path('verify_shop', views.verify_shop, name="verify_shop"),
    path('view_user', views.view_user, name="view_user"),
    path('view_booking', views.view_booking, name="view_booking"),
    path('complaints_replay', views.complaints_replay, name="complaints_replay"),
    path('complaints_replay', views.complaints_replay, name="complaints_replay"),
    path('replay/<int:id>', views.replay, name="replay"),
    path('sendreplay', views.sendreplay, name="sendreplay"),



    path('add_service',views.add_service,name="add_service"),
    path('assign_deliveryboy',views.assign_deliveryboy,name="assign_deliveryboy"),
    path('manage_service', views.manage_service, name="manage_service"),
    path('shop_home', views.shop_home, name="shop_home"),
    path('update_status', views.update_status, name="update_status"),
    path('view_booking', views.view_booking, name="view_booking"),
    path('view_assigned_work', views.view_assigned_work, name="view_assigned_work"),


    path('logincode', views.logincode,name="logincode"),
    path('logoutcode', views.logoutcode,name="logoutcode"),
    path('shopregistercode', views.shopregistercode, name="shopregistercode"),
]
