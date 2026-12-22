M.K TRAVEL AND TRADE CENTRE — LOCAL BACKEND STARTER
===================================================

WHAT IS INCLUDED
- Django backend with SQLite database for local development
- Candidate registration, login, logout and candidate dashboard
- Published vacancy listing and vacancy detail pages
- Job application form with resume upload (PDF/DOC/DOCX, max 5 MB)
- Admin panel for vacancies, candidate profiles, applications and enquiries
- Application status management
- Enquiry form stored in the database
- Company contact and the three branch locations added from details supplied

IMPORTANT BEFORE PUBLIC LAUNCH
1. This is a development starter, not a production-ready recruitment platform.
2. Confirm the exact legal company name, branch addresses, phone and email with the agency owner.
3. The address text provided for Gopalganj/Patna/Ghansoli is approximate; add full postal addresses and map pins after confirmation.
4. Add and verify the agency's applicable registration/Recruiting Agent details and employer/job authorisations before displaying claims or publishing vacancies. Do not publish sample or unverified jobs.
5. Candidate CVs and personal data are sensitive. Before public launch, configure private file storage, HTTPS, access controls, backups, retention/deletion rules, privacy notice and consent. Do not use the local media folder as public production storage.
6. Configure real SMTP credentials for email notifications. Current default prints email to the local terminal.
7. Set a strong DJANGO_SECRET_KEY, DJANGO_DEBUG=0, correct DJANGO_ALLOWED_HOSTS and production database. Run Django deployment checks.

RUN ON WINDOWS (PowerShell)
1. Install Python 3.11 or newer from python.org and select Add Python to PATH.
2. Extract the ZIP file.
3. Open the folder: mk_travel_website\backend
4. Click the folder address bar, type powershell, press Enter.
5. Run these commands one by one:

   py -m venv .venv
   .venv\Scripts\Activate.ps1
   py -m pip install -r requirements.txt
   py manage.py migrate
   py manage.py createsuperuser
   py manage.py runserver

6. Open http://127.0.0.1:8000/ in Chrome.
7. Admin panel: http://127.0.0.1:8000/admin/
8. Login with the superuser username/password created in step 5.
9. Add a Vacancy in admin, fill in accurate verified details, tick Is published, and save.
10. Candidate registration: http://127.0.0.1:8000/register/
11. Candidate dashboard: http://127.0.0.1:8000/dashboard/

If PowerShell blocks activation, run:
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
then activate the environment again.

NOTE: The Django admin is the first admin dashboard version. Restrict admin accounts to authorised agency staff only. Do not share admin passwords.
