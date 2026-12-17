DJANGO PERSONAL PORTFOLIO — START HERE
======================================

WHAT IS INCLUDED
- Django website with responsive Bootstrap 5 frontend
- SQLite database (no MySQL/PostgreSQL required)
- Django admin panel to manage all portfolio content
- Profile photo, project images, certificate images and resume uploads
- Skills, education, projects, certificates and social links
- Contact form messages saved in the admin panel
- Windows setup and deployment notes

IMPORTANT
This is a starter portfolio. Replace the sample profile text with your own details.
The ThemeWagon reference URL was not included in the request, so this package uses
an original clean Bootstrap portfolio design rather than copying a specific template.

A. RUN ON WINDOWS (VS CODE OR CMD)
----------------------------------
1. Extract this ZIP file.
2. Open the extracted folder "django_personal_portfolio" in VS Code.
3. Open Terminal > New Terminal.
4. Confirm Python is installed:
      py --version

5. Create a virtual environment:
      py -m venv venv

6. Activate it in Windows CMD:
      venv\Scripts\activate

   In PowerShell, use:
      .\venv\Scripts\Activate.ps1

7. Install packages:
      py -m pip install -r requirements.txt

8. Create database tables:
      py manage.py makemigrations portfolio
      py manage.py migrate

9. Create your admin username and password:
      py manage.py createsuperuser

10. Start the website:
      py manage.py runserver

11. Open:
      Website: http://127.0.0.1:8000/
      Admin:   http://127.0.0.1:8000/admin/

B. ADD YOUR PORTFOLIO DETAILS
-----------------------------
1. Open http://127.0.0.1:8000/admin/
2. Sign in using the superuser credentials you created.
3. Open "Site profile" and add your name, headline, about text, email,
   phone, location, profile picture and resume.
4. Add entries under Skills, Education, Projects, Certificates and Social links.
5. Upload images using the image fields. Use JPG, PNG or WebP images.
6. Open the home page and refresh it to see your changes.

All website content is read from the SQLite database. You do not need to edit
HTML to update your profile. Contact form submissions appear under Contact messages.

C. COMMON COMMANDS
------------------
Activate environment:
    venv\Scripts\activate

Run website:
    py manage.py runserver

Create migrations after changing models:
    py manage.py makemigrations
    py manage.py migrate

Create another admin:
    py manage.py createsuperuser

Stop server:
    Press CTRL + C in the terminal.

D. FREE HOSTING — IMPORTANT SQLITE NOTE
---------------------------------------
SQLite is included as requested. It is excellent for a personal portfolio and
works locally. Before choosing a free host, check its current free-tier rules.

Some free application hosts use temporary filesystems or may delete local files
when an instance is replaced. On such hosts, db.sqlite3 and uploaded media can
be lost. Do not deploy this SQLite version to an ephemeral filesystem if you
need permanent data and uploads.

A practical free option to investigate is PythonAnywhere's free web-app plan:
https://www.pythonanywhere.com/
Check its current Python version, free-plan web app availability, storage and
static/media configuration before deploying, because plan limits can change.

General PythonAnywhere deployment outline:
1. Create an account and a new Python web app using a supported Python version.
2. Upload this project folder to your PythonAnywhere account.
3. Create a virtual environment and install requirements.txt.
4. In the Web tab, set the WSGI file to import:
       portfolio_project.wsgi
5. Set the project source path to the folder containing manage.py.
6. Configure the WSGI file to add that folder to sys.path and set:
       os.environ.setdefault("DJANGO_SETTINGS_MODULE", "portfolio_project.settings")
7. Set environment variables:
       DJANGO_DEBUG=False
       DJANGO_SECRET_KEY=<a-long-random-secret>
       DJANGO_ALLOWED_HOSTS=<your-username>.pythonanywhere.com
8. Run migrations from a Bash console:
       python manage.py migrate
       python manage.py createsuperuser
       python manage.py collectstatic --noinput
9. In the Web tab, configure static files:
       URL: /static/
       Directory: <project-folder>/staticfiles
10. Configure media files:
       URL: /media/
       Directory: <project-folder>/media
11. Reload the web app and test both the website and /admin/.

For production, set DEBUG=False, use a unique secret key, restrict ALLOWED_HOSTS,
and keep backups of db.sqlite3 and media/. Never share your admin password.

E. TROUBLESHOOTING
------------------
"py is not recognized":
- Install Python from https://www.python.org/downloads/
- During installation, enable "Add Python to PATH".
- Restart VS Code after installation.

"No module named django":
- Activate venv and run: py -m pip install -r requirements.txt

"no such table":
- Run: py manage.py migrate

"Image does not appear":
- Confirm you uploaded it in Admin.
- Check that the media file exists inside the media folder.
- During local development, DEBUG should be True.

"Invalid HTTP_HOST header":
- Add the host name to DJANGO_ALLOWED_HOSTS.

F. PROJECT STRUCTURE
--------------------
manage.py
requirements.txt
portfolio_project/     Django settings, URLs, WSGI
portfolio/             Models, views and admin configuration
templates/portfolio/   HTML template
static/css/            Custom CSS
media/                 Uploaded profile/project/certificate images (created at runtime)
db.sqlite3             SQLite database (created after migrate)

You can now build and manage your portfolio from the Django admin panel.
