from django.db import models

# Create your models here.

class Public_news(models.Model):
    news = models.CharField(max_length=200)
    date= models.DateField()
    news_pdf =models.FileField(upload_to = 'static/documents/')
    created= models.DateField(auto_now_add=True)
    modified= models.DateField(auto_now=True)

    def __str__(self):
        return f"{'self.news, self.date, self.news_pdf, self.created, self.modified'}"

class E_newsletter(models.Model):
    news_data = models.CharField(max_length=250)
    date_data= models.DateField()
    news_pdf =models.FileField(upload_to = 'static/documents/')
    created_to= models.DateField(auto_now_add=True)
    modified_to = models.DateField(auto_now=True)

    def __str__(self):
        return f"{'self.news, self.date, self.news_pdf, self.created, self.modified'}"

class Commissioner(models.Model):
    name = models.CharField(max_length=100)
    profile = models.ImageField(upload_to='static/Image/')
    message = models.CharField(max_length=250)
    created = models.DateField(auto_now_add=True)
    modified=models.DateField(auto_now=True)

    def __str__(self):
        return f"{'self.name, self.profile_pic, self.message, self.created, self.modified'}"


class Mayor(models.Model):
    name=models.CharField(max_length=50)
    message=models.CharField(max_length=200)
    pic = models.ImageField(upload_to='static/Image/')
    created= models.DateTimeField(auto_now_add=True)
    modified= models.DateTimeField(auto_now=True)
    def __str__(self):
        return f"{'self.name, self.message, self.pic, self.created, self.modified'}"


class Helpline(models.Model):
    name = models.CharField(max_length=100)
    phone= models.CharField()
    created= models.DateTimeField(auto_now_add=True)
    modified= models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{'self.name, self.phone, self.created, self.modified'}"

class Slider(models.Model):
    pic = models.ImageField(upload_to='static/Inage/')
    created_to = models.DateField(auto_now_add=True)
    modified_to = models.DateTimeField(auto_now=True)
    def __str__(self):
        return f"{'self.pic, self.created_to, self.modified_to'}"

class Slide_side(models.Model):
    pic = models.ImageField(upload_to='static/Inage/')
    created = models.DateField(auto_now_add=True)
    modified = models.DateField(auto_now=True)

    def __str__(self):
        return f"{'self.pic, self.created, self.modified'}"

class Marquee(models.Model):
    picture= models.ImageField(upload_to='static/Inage/')
    created = models.DateField(auto_now_add=True)
    modified = models.DateField(auto_now=True)
    def __str__(self):
        return f"{'self.picture, self.created, self.modified'}"

class Dail(models.Model):
    dail_pic= models.ImageField(upload_to='static/Inage/')
    created = models.DateField(auto_now_add=True)
    modified= models.DateField(auto_now=True)
    def __str__(self):
        return f"{'self.dail_pic, self.created, self.modified'}"

class Notice(models.Model):
    notice_pic = models.ImageField(upload_to='static/Inage/')
    created = models.DateField(auto_now_add=True)
    modified = models.DateField(auto_now=True)
    def __str__(self):
        return f"{'self.notice_pic, self.created, self.modified'}"

class Vistors(models.Model):
    count=models.PositiveIntegerField(default=0)
    created=models.DateField(auto_now_add=True)
    modified=models.DateField(auto_now=True)
    def __str__(self):
        return f"{'self.count, self.created, self.modified'}"

# Incomplete work
class Gallery(models.Model):
    name= models.CharField()
    pic = models.ImageField(upload_to='static/Image/')
    created= models.DateTimeField(auto_now_add=True)
    modified= models.DateTimeField(auto_now=True)
    def __str__(self):
        return f"{'self.name, self.pic, self.created, self.modified'}"

class User(models.Model):
    name=models.CharField()
    username=models.EmailField(unique=True)
    password= models.CharField(max_length=255)
    created_to= models.DateTimeField(auto_now_add=True)
    modified_to = models.DateField(auto_now=True)

    def __str__(self):
        return f"{'self.name, self.username, self.password, self.created_to, self.modified_to'}"
