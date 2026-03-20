from django.shortcuts import render,redirect
from .models import *
from django.core.exceptions import ValidationError
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required



# Create your views here.

def index(request):
    return render(request, 'mainnagar.html')

def main_gallery(request):
  return render(request, 'sub_template/gallery.html')

def tender(request):
  return render(request, 'sub_template/tender.html')

def contact(request):
  return render(request, 'sub_template/contact.html')

@login_required(login_url='login')
def dashboard(request, slug):
    context={
      'slug': slug
    }
    return render(request, 'dashboard/dashboard.html')

#Public_news

def validate_file_extension(file_type):
  def validate(file):
      allowed_extensions = {
        'documents': ['pdf', 'docx', 'doc'],
        'image': ['jpg', 'jpeg', 'png', 'gif']
      }
      if file_type not in allowed_extensions:
        raise ValueError('Invalid file type')
      if not file.name.endswith(tuple(allowed_extensions[file_type])):
        raise ValidationError(f"Please select a valid {file_type} file")
  return validate
    
def publicnews(request):
  if request.method == 'POST':
    news = request.POST.get('news')
    date=request.POST.get('date')
    if request.FILES.get('document'):
      try:
        validate_file_extension('documents')(request.FILES.get('document'))
        document = request.FILES.get('document')
      except ValidationError as e:
        error_message = e.message
        return render(request, 'dashboard/publicnews.html', {'error_message': error_message})
    Public_news.objects.create(news=news, date=date, news_pdf=document)
    return redirect('dashboard')
  return render(request, 'dashboard/publicnews.html')


def e_newsletter(request):
  if request.method == 'POST':
    news = request.POST.get('name')
    date=request.POST.get('date')
    if request.FILES.get('documents'):
      try:
        validate_file_extension('documents')(request.FILES.get('documents'))
        document1 = request.FILES.get('documents')
      except ValidationError as e:
        error_message = e.message
        return render(request, 'dashboard/e_newsletter.html', {'error_message': error_message})
    E_newsletter.objects.create(news_data=news, date_data=date, news_pdf=document1)
    return redirect('dashboard')
  return render(request, 'dashboard/e_newsletter.html')


def mayor(request):
  if request.method == 'POST':
    delete= Mayor.objects.all()
    delete.delete()
    name = request.POST.get('name')
    message=request.POST.get('message')
    if request.FILES.get('pic'):
      try:
        validate_file_extension('image')(request.FILES.get('pic'))
        pic1 = request.FILES.get('pic')
      except ValidationError as e:
        error_message = e.message
        return render(request,'dashboard/mayor.html', {'error_message': error_message})
    Mayor.objects.create(name=name,message=message, pic=pic1 )
    return redirect('dashboard')
  return render(request,'dashboard/mayor.html')


def commissioner(request):
  if request.method == 'POST':
    delete= Commissioner.objects.all()
    delete.delete()
    name = request.POST.get('com_name')
    message=request.POST.get('com_msg')
    if request.FILES.get('com_pic'):
      try:
        validate_file_extension('image')(request.FILES.get('com_pic'))
        pic = request.FILES.get('com_pic')
      except ValidationError as e:
        error_message = e.message
        return render(request,'dashboard/Commissioner.html', {'error_message': error_message})
    Commissioner.objects.create(name=name,message=message, profile=pic)
    return redirect('dashboard')
  return render(request,'dashboard/Commissioner.html')

def dashboard_gallery(request):
  if request.method == 'POST':
    name= request.POST.get('sec_name')
    if request.FILES.get('sec_pic'):
      try:
        validate_file_extension('image')(request.FILES.get('sec_pic'))
        pic = request.FILES.get('sec_pic')
      except ValidationError as e:
        error_message= e.message
        return render(request,'dashboard/gallery.html',{'error_message':error_message})
      Gallery.objects.create(name=name, pic=pic)
      return redirect('dashboard')
  return render(request, 'dashboard/gallery.html', {'error_message': error_message})

def slider(request):
    if request.method == 'POST':
      
        if request.FILES.get('slider_pic'):
          try:
              validate_file_extension('image')(request.FILES.get('slider_pic'))
              pic = request.FILES.get('slider_pic')
          except ValidationError as e:
              error_message = e.message
              return render(request, 'dashboard/slider.html', {'error_message': error_message})
          Slider.objects.create(pic=pic)
          return redirect('dashboard')
    return render(request, 'dashboard/slider.html')

def side_slider(request):
    if request.method == 'POST':
      
        if request.FILES.get('slider_profile'):
          try:
              validate_file_extension('image')(request.FILES.get('slider_profile'))
              pic = request.FILES.get('slider_profile')
          except ValidationError as e:
              error_message = e.message
              return render(request, 'dashboard/slide_slider.html', {'error_message': error_message})
          Slide_side.objects.create(pic=pic)
          return redirect('dashboard')
    return render(request, 'dashboard/slide_slider.html')


def helpline(request):
  if request.method == 'POST':
    help_name= request.POST.get('help_name')
    help_number= request.POST.get('help_number')
    Helpline.objects.create(name=help_name, phone=help_number)  
    return redirect('dashboard')
  return render(request, 'dashboard/helpline.html')

def marquee(request):
  if request.method == 'POST':

    if request.FILES.get('maker_pic'):
      try:
          validate_file_extension('image')(request.FILES.get('maker_pic'))
          picture = request.FILES.get('maker_pic')
      except ValidationError as e:
          error_message = e.message
          return render(request, 'dashboard/slide_slider.html', {'error_message': error_message})
      Marquee.objects.create(picture=picture)
      return redirect('dashboard')
  return render(request, 'dashboard/maker_views.html')


def dail(request):
  if request.method == 'POST':
    delete= Dail.objects.all()
    delete.delete()
    if request.FILES.get('dail_pic'):
      try:
          validate_file_extension('image')(request.FILES.get('dail_pic'))
          dail_pic = request.FILES.get('dail_pic')
      except ValidationError as e:
          error_message = e.message
          return render(request, 'dashboard/dail.html', {'error_message': error_message})
    Dail.objects.create(dail_pic=dail_pic)
    return redirect('dashboard')
  return render(request, 'dashboard/dail.html')

def notice(request):
  if request.method == 'POST':
    delete= Notice.objects.all()
    delete.delete()
    if request.FILES.get('notice'):
      try:
        validate_file_extension('image')(request.FILES.get('notice'))
        notice_pic = request.FILES.get('notice')
      except ValidationError as e:
        error_message = e.message
        return render(request, 'dashboard/notice.html', {'error_message': error_message})
      Notice.objects.create(notice_pic=notice_pic)
    return redirect('dashboard')
  return render(request, 'dashboard/notice.html')

def index(request):
  key = Mayor.objects.all()
  fetch_data=E_newsletter.objects.all()
  fetch_data1=Public_news.objects.all()
  value = Commissioner.objects.all()
  crop=Slider.objects.all()
  img =Slide_side.objects.all()
  oppo = Helpline.objects.all()
  none=Marquee.objects.all()
  call= Dail.objects.all()
  note= Notice.objects.all()
  return render(request,'mainnagar.html', {'note': note, 'mayor': key, 'news': fetch_data, 'data':fetch_data1, 'able': value, 'data_bro': crop, 'img': img, 'pop': oppo, 'none': none, 'call': call})


def main_gallery(request):
  gap= Gallery.objects.all()
  return render(request, 'sub_template/gallery.html', {'able': gap})

def vistor(request):
  counter,created=Vistors.objects.get_or_create(id=1)
  counter.count+=1
  counter.save()
  return render(request, 'mainnagar.html', {"count": counter.count})

def login_user(request):
  if request.method=='POST':
    username = request.POST.get('username')
    password= request.POST.get('password')
    user = authenticate(request, username=username, password=password)
    
    if user is not None:
      login(request, user)
      messages.success(request, "Login successful user.") # Login successful.
      return redirect('dashboard')
    else:
      messages.error(request, "Invalid credentials.") # Invalid username or password.
      return redirect('index')

  return render(request, 'sub_template/login.html')


def register_user(request):
  if request.method == 'POST':
    name=request.POST.get('name')
    username=request.POST.get('username')
    password=request.POST.get('password')

    if User.objects.filter(username=username).exists(): 
      messages.already(request, "Already u have a account.")#user already exists
      return render('login')

    user=User.objects.create_user(username=username, password=password)
    messages.create(request, "Account create succssefull.") #user access successful
    return redirect('login_user')
  return render(request, 'sub_template/register.html')

def logout_user(request):
  logout(request)
  return redirect('mainnagar')