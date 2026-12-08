# 💍 Dream Weddings

**Dream Weddings** is a Django web application for exploring wedding packages, discovering professional wedding services, browsing real wedding galleries, and submitting personalized wedding inquiries.

Originally developed for the **SoftUni Python Web – Django Basics** course, the project was extended for the **Django Advanced** course with authentication, permissions, inquiry management, REST API, asynchronous tasks, automated tests, and production deployment.

**Live application:** [Dream Weddings](https://dream-weddings.polandcentral.cloudapp.azure.com/)

## ✨ Features

### 💒 Wedding Packages & Reviews

- Browse wedding packages, pricing, included services, and average customer ratings.
- Create, edit, and delete packages with the appropriate permissions.
- Add package images via URL or file upload and select services grouped by category.
- Submit reviews as an authenticated user and edit or delete your own reviews.

### 📸 Wedding Services

- Explore Photography, Videography, DJ, and Decoration services.
- View service descriptions and contact information.
- Create, edit, and delete services with the appropriate permissions.

### 💑 Real Weddings & Galleries

- Explore real wedding stories, locations, dates, services, and photo galleries.
- Manage real weddings and gallery images with the appropriate permissions.
- Select services grouped by category and validate dates for completed weddings.

### 👤 User Accounts

- Custom user model with email-based authentication, registration, login, and logout.
- Personal profile viewing and editing.
- Password change and email-based password reset, with background confirmation notifications.

### 💌 Wedding Inquiries

- Authenticated users can submit inquiries for selected wedding packages and track their status.
- Permission-protected management interface for reviewing, approving, or rejecting inquiries.
- Wedding date validation and restrictions on further status changes after processing.
- Asynchronous email notifications upon approval or rejection.

### 🎨 Additional Features

- Contact form with asynchronous email delivery and Redis-backed rate limiting.
- Responsive design with mobile and tablet navigation.
- Custom 404 and 500 error pages, phone-number template filter, form validation, feedback messages, and deletion confirmation pages.
- Graceful handling of protected deletions (`ProtectedError`), preserving related records and displaying user-friendly feedback.

## 🔐 User Roles & Permissions

| Role | Access |
| --- | --- |
| Guest | Browse public wedding packages, services, galleries, and reviews. |
| Registered user | Manage their own profile and reviews; submit and view personal inquiries. |
| Manager | Manage assigned content and/or process inquiries according to granted permissions. |
| Administrator | Access Django Admin and manage data, users, groups, and permissions according to assigned privileges. Superusers have full access. |

Django groups and model permissions control management access. Inquiry managers require `inquiries.view_weddinginquiry` and `inquiries.change_weddinginquiry` to view and process inquiries.

## 🛠️ Technologies

- **Backend:** Python 3.13, Django 6.1.1, Django REST Framework
- **Database & background tasks:** PostgreSQL 18, Redis 7, Celery
- **Email:** Mailjet SMTP
- **Frontend:** HTML5, CSS3, Django Template Language
- **Testing:** Django TestCase, Model Bakery, unittest.mock
- **Deployment:** Docker, Docker Compose, Gunicorn, Nginx, Microsoft Azure, Let's Encrypt
- **Utilities:** Pillow, python-dotenv, django-ratelimit, Git & GitHub

## 🚀 Installation & Setup

Docker Compose is the recommended setup. Install Docker with the Compose plugin (Docker Desktop is suitable for Windows).

### 1. Clone the repository

```bash
git clone https://github.com/nikolaygrakow/Dream-Weddings.git
cd Dream-Weddings
```

### 2. Configure environment variables

Create a `.env` file in the project root:

```env
SECRET_KEY=your_django_secret_key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

DB_NAME=dream_weddings
DB_USER=your_database_user
DB_PASSWORD=your_database_password
DB_HOST=localhost

EMAIL_HOST=in-v3.mailjet.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your_mailjet_api_key
EMAIL_HOST_PASSWORD=your_mailjet_secret_key
DEFAULT_FROM_EMAIL=your_verified_sender@example.com
CONTACT_EMAIL=your_contact_email@example.com

CELERY_BROKER_URL=redis://localhost:6379/0
REDIS_CACHE_URL=redis://localhost:6379/1
```

Replace placeholders with your own values. Mailjet requires valid SMTP credentials and a verified sender. Docker Compose overrides the database and Redis host settings for container networking. Never commit `.env` or real credentials.

### 3. Build and initialize the application

```bash
docker compose up -d --build
docker compose exec web python manage.py migrate
docker compose exec web python manage.py collectstatic --noinput
```

Optionally load the demo fixture as described below, then create an administrator:

```bash
docker compose exec web python manage.py createsuperuser
```

Open [http://localhost/](http://localhost/) or [Django Admin](http://localhost/admin/). PostgreSQL, Redis, Gunicorn, the Celery worker, and Nginx are started by Compose.

### Alternative: Local Python development

With Python 3.13, PostgreSQL and Redis installed and running, create a database matching `.env`, then run:

```bash
python -m venv .venv
```

Activate with `.venv\Scripts\Activate.ps1` in Windows PowerShell or `source .venv/bin/activate` on Linux/macOS.

```bash
pip install -r requirements.txt
python manage.py migrate
# Optionally load the demo fixture before creating an administrator.
python manage.py createsuperuser
python manage.py runserver
```

In a separate activated terminal, start the worker with `celery -A weddingProject worker --loglevel=info` (use `--pool=solo` for local Windows development). Open http://127.0.0.1:8000/.

## 📦 Demo Data

The optional `demo_data.json` fixture provides a ready-to-explore demonstration of the application:

| Data | Count |
| --- | ---: |
| Wedding services | 8 |
| Wedding packages | 3 |
| Demo user accounts | 3 |
| Permission groups | 2 |
| Customer reviews | 5 |
| Wedding inquiries | 6 (2 pending, 2 approved, 2 rejected) |
| Real weddings | 1 |
| Gallery images | 3 |

After applying migrations, load the fixture into a fresh development database, preferably before creating other users or groups:

```bash
docker compose exec web python manage.py loaddata demo_data.json
```

For local Python development, use `python manage.py loaddata demo_data.json`.

### Demo accounts

| Email | Role |
| --- | --- |
| `emma@example.com` | Registered user |
| `daniel@example.com` | Registered user |
| `manager@example.com` | Service and wedding manager with inquiry management permissions |

The fixture includes the `ServiceManagers` and `WeddingManagers` groups. To set a local demo account password, run the following command and enter a password when prompted (repeat for the other accounts as needed):

```bash
docker compose exec web python manage.py changepassword manager@example.com
```

For local Python development, omit `docker compose exec web`. Demo accounts are not administrators; create a separate superuser for Django Admin.

The fixture contains database records and image paths, not image binaries. Two package images are included in the repository; the third package uses an external image URL. Gallery uploads must be supplied separately under `media/gallery_images/` (or copied into the Docker media volume) using the filenames referenced in the fixture. The external image also requires network access.

Use demo data only in an isolated demonstration environment. Do not load it into an existing production database, as fixture records may overwrite existing records with matching primary keys. Avoid sending real emails to demo addresses.

## 🌐 REST API

Read-only endpoints implemented with Django REST Framework:

| Method | Endpoint | Access |
| --- | --- | --- |
| GET | `/api/weddings/` | Public |
| GET | `/api/weddings/<pk>/` | Public |
| GET | `/api/services/` | Public |
| GET | `/api/inquiries/` | Authenticated |

The inquiry endpoint returns only the authenticated user's own inquiries. Wedding endpoints use service prefetching to reduce database queries.

## ⚙️ Asynchronous Tasks

Celery uses Redis as its message broker to handle background email delivery through Mailjet:

- Inquiry approval and rejection notifications.
- Notifications after successful password changes and resets.
- Contact form email delivery.

Inquiry status and password confirmation tasks use `delay_on_commit()` to dispatch after successful database commits. The initial password reset link is handled by Django's password reset functionality.

## 🧪 Automated Tests

The project includes **20 automated tests** using Django's testing framework, Model Bakery, and mocking where appropriate.

| Application | Tests | Coverage |
| --- | ---: | --- |
| accounts | 7 | Registration, login, profile access, password notification task |
| inquiries | 8 | Permissions, date validation, creation, approval, status restrictions, email task |
| weddings | 3 | Package image requirements and real wedding date validation |
| common | 2 | Contact form validation |
| **Total** | **20** | |

```bash
docker compose exec web python manage.py test
```

For local Python development, run `python manage.py test`. The database user must have permission to create a test database. Background task dispatch is mocked where appropriate; the suite does not verify live SMTP delivery.

## 🛡️ Security

- Django authentication, password hashing, password validators, and unique email addresses.
- Permission-based management access and ownership checks for personal data and reviews.
- CSRF protection, clickjacking protection, and server-side validation.
- Redis-backed contact form rate limiting (five POST requests per minute using the IP key).
- Environment-based configuration for sensitive credentials.
- Production HTTPS redirection, secure session and CSRF cookies, and forwarded HTTPS protocol handling.
- `DEBUG=False` and explicitly configured allowed hosts in production.

## 🚢 Production Deployment

The application is deployed on a Microsoft Azure Linux virtual machine using Docker Compose. Nginx serves static and media files, terminates HTTPS with Let's Encrypt certificates, and proxies application requests to Gunicorn. PostgreSQL, Redis, and the Celery worker run in separate containers. Named volumes persist database, static, and media files.

The production configuration is defined in `compose.prod.yaml` and `nginx/production.conf`. On the configured server, set `DEBUG=False`, use a production secret key and credentials, and set `ALLOWED_HOSTS=dream-weddings.polandcentral.cloudapp.azure.com`. The production Nginx configuration requires valid certificates under `/etc/letsencrypt` for that hostname.

```bash
docker compose -f compose.yaml -f compose.prod.yaml up -d --build
docker compose -f compose.yaml -f compose.prod.yaml exec web python manage.py migrate
docker compose -f compose.yaml -f compose.prod.yaml exec web python manage.py collectstatic --noinput
```

Run the production test suite with:

```bash
docker compose -f compose.yaml -f compose.prod.yaml exec web python manage.py test
```

For another deployment hostname, update the Nginx server name, certificate paths, and allowed hosts accordingly. Keep certificate renewal and database/media backups configured on the host.

## 📁 Project Structure

```text
Dream-Weddings/
├── accounts/          # Authentication and profiles
├── api/               # REST endpoints and serializers
├── common/            # Shared features and contact form
├── inquiries/         # Inquiry workflow
├── services/          # Wedding services
├── weddings/          # Packages, reviews and real weddings
├── weddingProject/    # Settings, URLs and Celery configuration
├── templates/         # HTML templates
├── static/            # CSS and static assets
├── nginx/             # Local and production proxy configuration
├── Dockerfile
├── compose.yaml
├── compose.prod.yaml
├── demo_data.json
├── manage.py
├── requirements.txt
└── README.md
```

## 🔮 Future Improvements

- ⏳ Desktop account dropdown menu with quick access to My Profile, My Inquiries, and Logout.
- ⏳ Email address change with confirmation.

## 👨‍💻 Author

Developed by **Nikolay Grakov** as part of the **SoftUni Python Web – Django Basics and Django Advanced** courses.
