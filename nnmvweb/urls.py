from django.urls import path
from .views import *

urlpatterns = [
    path('', index, name="mainnagar"),
    path('tender', tender, name="tender"),
    path('contact', contact, name="contact"),
    path('dashboard/<slug:slug>/', dashboard, name="dashboard"),
    path('main_gallery', main_gallery, name="main_gallery"),
    path('dashboard/publicnews', publicnews, name="publicnews"),
    path('dashboard/e_newsletter', e_newsletter, name="e_newsletter"),
    path('dashboard/mayor', mayor, name="mayor"),
    path('dashboard/commissioner', commissioner, name="commissioner"),
    path('dashboard/gallery_1', dashboard_gallery, name="gallery"),
    path('dashboard/slider', slider , name="slider"),
    path('dashboard/Slide_slider', side_slider , name="side_slider"),
    path('dashboard/helpline', helpline , name="helpline"),
    path('dashboard/marquee', marquee , name="marquee"),
    path('dashboard/dail', dail, name="dail"),
    path('dashboard/notice', notice, name="notice"),
    path('sub_template/login', login_user, name="login"),
    path('sub_template/register', register_user, name="register"),
    path('logout_user', logout_user, name="logout"),
    path('vistor', vistor, name="vistor"),
]
