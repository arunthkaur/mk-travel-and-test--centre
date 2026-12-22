import os
from django import forms
from django.contrib.auth.models import User
from .models import CandidateProfile, JobApplication, Enquiry
class RegistrationForm(forms.Form):
    full_name=forms.CharField(max_length=150); username=forms.CharField(max_length=150); email=forms.EmailField(); phone=forms.CharField(max_length=20); city=forms.CharField(max_length=100,required=False); password=forms.CharField(min_length=8,widget=forms.PasswordInput); confirm_password=forms.CharField(widget=forms.PasswordInput)
    def clean_username(self):
        v=self.cleaned_data['username']
        if User.objects.filter(username__iexact=v).exists(): raise forms.ValidationError('Username already exists.')
        return v
    def clean_email(self):
        v=self.cleaned_data['email']
        if User.objects.filter(email__iexact=v).exists(): raise forms.ValidationError('Email already registered.')
        return v
    def clean(self):
        d=super().clean()
        if d.get('password') and d.get('confirm_password') and d['password']!=d['confirm_password']: self.add_error('confirm_password','Passwords do not match.')
        return d
    def save(self):
        parts=self.cleaned_data['full_name'].strip().split(' ',1)
        u=User.objects.create_user(username=self.cleaned_data['username'],email=self.cleaned_data['email'],password=self.cleaned_data['password'],first_name=parts[0],last_name=parts[1] if len(parts)>1 else '')
        CandidateProfile.objects.create(user=u,phone=self.cleaned_data['phone'],city=self.cleaned_data.get('city',''))
        return u
class ApplicationForm(forms.ModelForm):
    class Meta:
        model=JobApplication; fields=['phone','cover_note','resume']; widgets={'cover_note':forms.Textarea(attrs={'rows':4})}
    def clean_resume(self):
        f=self.cleaned_data['resume']; ext=os.path.splitext(f.name)[1].lower()
        if ext not in {'.pdf','.doc','.docx'}: raise forms.ValidationError('Upload PDF, DOC or DOCX only.')
        if f.size>5*1024*1024: raise forms.ValidationError('Maximum file size is 5 MB.')
        return f
class EnquiryForm(forms.ModelForm):
    class Meta:
        model=Enquiry; fields=['name','phone','email','destination','message']
