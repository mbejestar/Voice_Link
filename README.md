# VoiceLink (Auth-enabled)
Signup, login, logout, profile, and password reset added.

## Run
```bat
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
- Visit `/accounts/signup/` to create an account
- Visit `/accounts/login/` to log in
- Password reset emails print to the console
