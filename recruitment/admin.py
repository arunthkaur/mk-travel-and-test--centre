from django.contrib import admin
from .models import Vacancy,CandidateProfile,JobApplication,Enquiry
@admin.register(Vacancy)
class VacancyAdmin(admin.ModelAdmin):
    list_display=('title','country','city','is_published','created_at'); list_filter=('country','is_published','category'); search_fields=('title','employer_name','country'); list_editable=('is_published',)
@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display=('candidate','vacancy','status','applied_at'); list_filter=('status','vacancy__country'); search_fields=('candidate__username','candidate__first_name','vacancy__title'); list_editable=('status',); readonly_fields=('candidate','vacancy','phone','cover_note','resume','applied_at')
@admin.register(CandidateProfile)
class CandidateProfileAdmin(admin.ModelAdmin): list_display=('user','phone','city'); search_fields=('user__username','phone','city')
@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin): list_display=('name','phone','destination','is_contacted','created_at'); list_filter=('destination','is_contacted'); search_fields=('name','phone','email'); list_editable=('is_contacted',)
admin.site.site_header='M.K Travel and Trade Centre — Administration'
