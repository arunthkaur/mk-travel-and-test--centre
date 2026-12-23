from django.conf import settings
from django.db import models
from django.core.validators import FileExtensionValidator
class Vacancy(models.Model):
    title=models.CharField(max_length=140); employer_name=models.CharField(max_length=160,blank=True); country=models.CharField(max_length=80); city=models.CharField(max_length=100,blank=True); category=models.CharField(max_length=100,blank=True); salary_text=models.CharField(max_length=100,blank=True); description=models.TextField(); requirements=models.TextField(blank=True); closing_date=models.DateField(null=True,blank=True); pamphlet_image=models.ImageField(upload_to='job_pamphlets/images/',null=True,blank=True); pamphlet_pdf=models.FileField(upload_to='job_pamphlets/pdfs/',null=True,blank=True,validators=[FileExtensionValidator(allowed_extensions=['pdf'])]); is_published=models.BooleanField(default=False); created_at=models.DateTimeField(auto_now_add=True); updated_at=models.DateTimeField(auto_now=True)
    class Meta: ordering=['-created_at']
    def __str__(self): return f'{self.title} — {self.country}'
class CandidateProfile(models.Model):
    user=models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='candidate_profile'); phone=models.CharField(max_length=20); city=models.CharField(max_length=100,blank=True); created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.user.get_full_name() or self.user.username
class JobApplication(models.Model):
    STATUS_CHOICES=[('pending','Pending'),('review','Under review'),('shortlisted','Shortlisted'),('interview','Interview'),('selected','Selected'),('rejected','Not selected')]
    candidate=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='job_applications'); vacancy=models.ForeignKey(Vacancy,on_delete=models.PROTECT,related_name='applications'); phone=models.CharField(max_length=20); cover_note=models.TextField(blank=True); resume=models.FileField(upload_to='candidate_resumes/%Y/%m/'); status=models.CharField(max_length=20,choices=STATUS_CHOICES,default='pending'); admin_note=models.TextField(blank=True); applied_at=models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering=['-applied_at']; constraints=[models.UniqueConstraint(fields=['candidate','vacancy'],name='one_application_per_candidate_vacancy')]
    def __str__(self): return f'{self.candidate} — {self.vacancy}'
class Enquiry(models.Model):
    name=models.CharField(max_length=120); phone=models.CharField(max_length=20); email=models.EmailField(blank=True); destination=models.CharField(max_length=80,blank=True); message=models.TextField(blank=True); created_at=models.DateTimeField(auto_now_add=True); is_contacted=models.BooleanField(default=False)
    class Meta: ordering=['-created_at']
    def __str__(self): return f'{self.name} — {self.phone}'
