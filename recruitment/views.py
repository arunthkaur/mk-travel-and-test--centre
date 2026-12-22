from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.conf import settings
from django.shortcuts import get_object_or_404,redirect,render
from .forms import RegistrationForm,ApplicationForm,EnquiryForm
from .models import Vacancy,JobApplication
COMPANY_PHONE='8292289406'; COMPANY_EMAIL='thakur80025@gmail.com'
BRANCHES=[{'city':'Gopalganj','region':'Bihar, India','address':'Sadhu Chowk, near Ganga Nursery, Revolt Agency, NH-28'},{'city':'Patna','region':'Bihar, India','address':'Zero Mile, Patna'},{'city':'Ghansoli','region':'Navi Mumbai, Maharashtra, India','address':'Ghansoli, Navi Mumbai'}]
def home(request): return render(request,'recruitment/index.html',{'jobs':Vacancy.objects.filter(is_published=True),'branches':BRANCHES,'company_phone':COMPANY_PHONE,'company_email':COMPANY_EMAIL})
def job_detail(request,pk): return render(request,'recruitment/job_detail.html',{'job':get_object_or_404(Vacancy,pk=pk,is_published=True)})
def register(request):
    if request.user.is_authenticated: return redirect('dashboard')
    form=RegistrationForm(request.POST or None)
    if request.method=='POST' and form.is_valid():
        u=form.save(); login(request,u); messages.success(request,'Candidate account created.'); return redirect('dashboard')
    return render(request,'recruitment/form_page.html',{'form':form,'heading':'Candidate registration','button':'Create account'})
def candidate_login(request):
    error=None
    if request.method=='POST':
        u=authenticate(request,username=request.POST.get('username',''),password=request.POST.get('password',''))
        if u: login(request,u); return redirect('dashboard')
        error='Username or password was not recognised.'
    return render(request,'recruitment/login.html',{'error':error})
def candidate_logout(request):
    if request.method=='POST': logout(request)
    return redirect('home')
@login_required
def dashboard(request): return render(request,'recruitment/dashboard.html',{'applications':JobApplication.objects.filter(candidate=request.user).select_related('vacancy')})
@login_required
def apply(request,job_id):
    job=get_object_or_404(Vacancy,pk=job_id,is_published=True)
    if JobApplication.objects.filter(candidate=request.user,vacancy=job).exists(): messages.info(request,'You already applied for this vacancy.'); return redirect('dashboard')
    try: phone=request.user.candidate_profile.phone
    except Exception: phone=''
    form=ApplicationForm(request.POST or None,request.FILES or None,initial={'phone':phone})
    if request.method=='POST' and form.is_valid():
        a=form.save(commit=False); a.candidate=request.user; a.vacancy=job; a.save(); messages.success(request,'Application submitted. Track its status in your dashboard.'); return redirect('dashboard')
    return render(request,'recruitment/form_page.html',{'form':form,'heading':'Apply: '+job.title,'button':'Submit application','job':job})
def enquiry(request):
    if request.method=='POST':
        form=EnquiryForm(request.POST)
        if form.is_valid():
            e=form.save()
            send_mail('New website enquiry — M.K Travel and Trade Centre',f'Name: {e.name}\nPhone: {e.phone}\nEmail: {e.email}\nDestination: {e.destination}\nMessage: {e.message}',settings.DEFAULT_FROM_EMAIL,[COMPANY_EMAIL],fail_silently=True)
            messages.success(request,'Thank you. Your enquiry has been received.')
        else: messages.error(request,'Please check the enquiry form.')
    return redirect('home')
