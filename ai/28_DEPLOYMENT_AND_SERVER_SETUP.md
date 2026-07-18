# DTM ONLINE ACADEMY

# DEPLOYMENT AND SERVER SETUP REQUIREMENTS

Version: 2.0

System Type:

Production Deployment Architecture


---

# 1. PURPOSE


Deployment System platformani lokal kompyuterdan real serverga chiqarish uchun ishlatiladi.


Maqsad:


- Stable production environment
- Secure server
- High availability
- Easy updates



---

# 2. DEPLOYMENT ARCHITECTURE


Production:


User


↓

Domain


↓

Nginx


↓

Gunicorn


↓

Django


↓

PostgreSQL



---

# 3. SERVER REQUIREMENTS


Minimum:


CPU:


2 Core



RAM:


4 GB



Storage:


50 GB SSD



OS:


Ubuntu Server LTS



---

# 4. RECOMMENDED SERVER


For starting:


Cloud VPS



Examples:


DigitalOcean


Hetzner


AWS


Google Cloud



---

# 5. SERVER ENVIRONMENT


Install:


Python


PostgreSQL


Nginx


Gunicorn


Redis


Git



---

# 6. PROJECT DEPLOYMENT STRUCTURE


Server:


/var/www/


└── dtm_platform/


    ├── project/


    ├── venv/


    ├── static/


    ├── media/


    └── logs/



---

# 7. GIT DEPLOYMENT WORKFLOW


Server receives code:



GitHub


↓

git pull


↓

Install dependencies


↓

Run migrations


↓

Collect static


↓

Restart services



---

# 8. PYTHON ENVIRONMENT


Use:


Virtual Environment



Example:


venv



Purpose:


Separate project dependencies



---

# 9. DEPENDENCY INSTALLATION


Install:


requirements.txt



Command purpose:


Install all required libraries



---

# 10. ENVIRONMENT VARIABLES


Production uses:


.env



Contains:


SECRET_KEY


DATABASE_URL


DEBUG=False


API_KEYS



---

# 11. DATABASE SETUP


Production database:


PostgreSQL



Configure:


Database user


Password


Permissions


Connection



---

# 12. DJANGO PRODUCTION SETTINGS


Required:


DEBUG=False


ALLOWED_HOSTS


Secure cookies


Static configuration



---

# 13. STATIC FILE DEPLOYMENT


Command:


collectstatic



Stores:


CSS


JS


Images



---

# 14. MEDIA FILE DEPLOYMENT


Media contains:


Videos


Documents


User files



Must have:


Correct permissions



---

# 15. GUNICORN CONFIGURATION


Purpose:


Run Django application.



Gunicorn manages:


Workers


Requests


Processes



---

# 16. NGINX CONFIGURATION


Responsibilities:


Serve static files


Serve media


Reverse proxy


SSL handling



---

# 17. DOMAIN CONNECTION


Process:


Buy domain


↓

Add DNS records


↓

Connect server IP


↓

Configure Nginx



---

# 18. HTTPS SETUP


Use:


SSL Certificate



Recommended:


Let's Encrypt



Purpose:


Encrypted communication



---

# 19. SYSTEM SERVICE MANAGEMENT


Use:


systemd



Services:


gunicorn.service


nginx.service



---

# 20. PROCESS MANAGEMENT


Monitor:


Django process


Database


Server resources



---

# 21. REDIS SETUP


Used for:


Caching


Background tasks


Celery



---

# 22. CELERY WORKER DEPLOYMENT


Background jobs:


Send notifications


Generate reports


AI tasks



---

# 23. FIREWALL CONFIGURATION


Allow only:


SSH


HTTP


HTTPS



Block:


Unused ports



---

# 24. SSH SECURITY


Recommended:


Disable root login


Use SSH keys


Change default settings



---

# 25. SERVER MONITORING


Track:


CPU


RAM


Disk


Network



---

# 26. LOG MANAGEMENT


Store:


Django logs


Nginx logs


Gunicorn logs


Security logs



---

# 27. UPDATE WORKFLOW


When new version:



Developer push


↓

Server pull


↓

Backup


↓

Migration


↓

Restart



---

# 28. ZERO DATA LOSS UPDATE


Before update:


Database backup


Check migrations


Test changes



---

# 29. ROLLBACK SYSTEM


If update fails:


Restore database


Return previous version



---

# 30. PRODUCTION TESTING


Before release:


Check:


Login


Payments


Lessons


Tests


Admin panel



---

# 31. SCALING PREPARATION


Future:


Load balancer


Multiple servers


Separate database


CDN



---

# 32. MEDIA SCALING


Large videos should move to:


Object storage



Examples:


S3


Cloud Storage



---

# 33. SECURITY CHECKLIST


Before launch:


✓ HTTPS enabled


✓ DEBUG disabled


✓ Backup configured


✓ Firewall active


✓ Secrets protected



---

# 34. DEPLOYMENT AUTOMATION


Future:


CI/CD pipeline


Automatic deployment



---

# 35. FINAL DEPLOYMENT PRINCIPLE


Production system must be:


Secure


Stable


Recoverable


Easy to update



The platform should work reliably for thousands of students.