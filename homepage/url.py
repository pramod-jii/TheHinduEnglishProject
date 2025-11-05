
from . import views
from django.urls import path, include
from django.contrib import admin

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('home', views.home, name='home'),




    path('aboutUs',views.aboutUs, name='aboutUs'),
    path('user_reg',views.user_reg, name='user_reg'),
    path('reg_data',views.reg_data, name='reg_data'),
    path('user_login', views.user_login, name='user_login'),
    path('userHome',views.userHome, name='userHome'),
    path('user_logout',views.user_logout, name='user_logout'),


    path('all_user_event',views.all_user_event, name='all_user_event'),




    path('login_data',views.login_data, name='login_data'),
    path('forget_user_send_email', views.forget_user_send_email, name='forget_user_send_email'),
    path('forget_user_send_email_data',views.forget_user_send_email_data, name='forget_user_send_email_data'),
    path('user_enter_otp_check',views.user_enter_otp_check, name='user_enter_otp_check'),
    path('user_update_pass_data',views.user_update_pass_data, name='user_update_pass_data'),


    path('ground_book',views.ground_book, name='ground_book'),
    path('ground_book_data',views.ground_book_data, name='ground_book_data'),



    path('admin_login',views.admin_login, name='admin_login'),
    path('adminHome',views.adminHome, name='adminHome'),
    path('admin_login_data',views.admin_login_data, name='admin_login_data'),
    path('admin_logout', views.admin_logout, name='admin_logout'),


    path('admin_all_ground_data', views.admin_all_ground_data, name='admin_all_ground_data'),
    path('admin_manage_event', views.admin_manage_event, name='admin_manage_event'),
    path('admin_add_event', views.admin_add_event, name='admin_add_event'),
    path('admin_add_event_data', views.admin_add_event_data, name='admin_add_event_data'),
    path('admin_event_delete', views.admin_event_delete, name='admin_event_delete'),

    path('admin_event_edit', views.admin_event_edit, name='admin_event_edit'),
    path('admin_edit_event_data', views.admin_edit_event_data, name='admin_edit_event_data'),



    path('add_english_articals', views.add_english_articals, name='add_english_articals'),
    path('the_hindu_new_english_form_input_data', views.the_hindu_new_english_form_input_data,
         name='the_hindu_new_english_form_input_data'),




# paytm Integrations



    path("donateUs/", views.donateUs, name="donateUs"),
    path("donateUs/donate", views.donate_page, name="donate_page"),
    path("payment/success/", views.payment_success, name="payment_success"),


]