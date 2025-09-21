# StrikeNet

StrikeNet is a **Django web app** for tracking invasive species like lionfish. Users can submit sightings with geolocation, images, and descriptions. Submitted images are optionally classified by an AI API to identify species and flags for invasive or huntable status.

---

## Features

- User registration and login  
- Submit reports with longitude, latitude, images, and descriptions  
- Media storage via Cloudinary  
- AI-powered image classification  
- View all reports with metadata  

---

## Tech Stack

- **Backend:** Django 5.2.6, Django REST Framework, JWT auth  
- **Database:** PostgreSQL  
- **Storage:** Cloudinary  
- **AI API:** External classification endpoint  

---

## Setup

```bash
git clone <repo-url>
cd StrikeNet
pip install -r requirements.txt

# Configure environment variables (.env)
# SECRET_KEY, DATABASE_URL, CLOUDINARY credentials

python manage.py migrate
python manage.py runserver
