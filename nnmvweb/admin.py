from django.contrib import admin
from .models import *
# Register your models here.

@admin.register(Public_news)
class Public_newsAdmin(admin.ModelAdmin):
    list_display= ('id', 'news', 'date', 'news_pdf','created', 'modified')

@admin.register(E_newsletter)
class E_newsletterAdmin(admin.ModelAdmin):
    list_display= ('id', 'news_data', 'date_data', 'news_pdf','created_to', 'modified_to')

@admin.register(Commissioner)
class CommissionerAdmin(admin.ModelAdmin):
    list_display= ('id', 'name', 'profile', 'message','created', 'modified')

@admin.register(Mayor)
class MayorAdmin(admin.ModelAdmin):
    list_display= ('id', 'name', 'message', 'pic', 'created', 'modified')

@admin.register(Helpline)
class HelplineAdmin(admin.ModelAdmin):
    list_display= ('id', 'name', 'phone', 'created', 'modified')

@admin.register(Slider)
class SliderAdmin(admin.ModelAdmin):
    list_display= ('id', 'pic', 'created_to', 'modified_to')

@admin.register(Slide_side)
class Slide_sideAdmin(admin.ModelAdmin):
    list_display= ('id', 'pic', 'created', 'modified')

@admin.register(Marquee)
class MarqueeAdmin(admin.ModelAdmin):
    list_display= ('id', 'picture', 'created', 'modified')

@admin.register(Dail)
class DailAdmin(admin.ModelAdmin):
    list_display = ('id', 'dail_pic', 'created', 'modified')

@admin.register(Notice)
class NoticeAdmin(admin.ModelAdmin):
    list_display=('id', 'notice_pic', 'created', 'modified')

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display= ('id', 'name', 'username', 'password', 'created_to', 'modified_to')

@admin.register(Vistors)
class VistorsAdmin(admin.ModelAdmin):
    list_display= ('id', 'count', 'created', 'modified')
# incomplete
@admin.register(Gallery)
class GalleryAdmin(admin.ModelAdmin):
    list_display= ('id', 'pic', 'created', 'modified')