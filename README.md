# 💍 Dream Weddings

**Dream Weddings** is a Django web application designed to help users explore wedding packages, discover professional wedding services, browse real wedding galleries, and submit personalized wedding inquiries.

The project was originally developed for the **SoftUni Python Web – Django Basics** course and extended as an individual practical assignment for the **Django Advanced** course.

## ✨ Features

### 💒 Wedding Management

- Browse available wedding packages, pricing, and included services.
- Create, edit, and delete wedding packages with the appropriate permissions.
- Add wedding images using either an image URL or a file upload.
- Select multiple services grouped by category when creating or editing a wedding package.
- View customer reviews and average ratings.
- Submit reviews as an authenticated user and edit or delete your own reviews.

### 📸 Service Management

- Explore wedding services across four categories:
  - Photography
  - Videography
  - DJ
  - Decoration
- View service descriptions and contact information.
- Create, edit, and delete services with the appropriate permissions.
- Validate service information through Django forms.

### 💑 Real Weddings & Galleries

- Explore real weddings, their locations, dates, and descriptions.
- Discover the professional services involved in each celebration.
- Select services grouped by category when creating or editing real wedding entries.
- Browse wedding photo galleries.
- Manage real wedding entries and gallery images with the appropriate permissions.
- Validate wedding dates to prevent future dates for completed weddings.

### 👤 User Accounts

- Custom user model with email-based authentication.
- User registration, login, and logout.
- Personal profile details and editing.
- Password change and email-based password reset.
- Email notifications following successful password changes and resets.

### 💌 Wedding Inquiry Management

- Submit an inquiry for a selected wedding package.
- View personal inquiries and track their status.
- Validate requested wedding dates.
- Manage inquiries through a permission-protected management interface.
- Approve or reject pending inquiries.
- Prevent further status changes after an inquiry has been processed.
- Send asynchronous email notifications when inquiries are approved or rejected.

### 🎨 Additional Features

- Functional contact form with asynchronous email delivery.
- Contact form rate limiting using Redis.
- Custom 404 error page.
- Custom Django template filter for formatting phone numbers.
- Responsive interface with a custom wedding-inspired design.
- Form validation and user-friendly feedback messages.
- Confirmation pages for deletion.
- Uploaded image handling using Django's media configuration.

## 🔐 User Roles and Permissions

- **Guest:** Browse wedding packages, services, real weddings, galleries, and public reviews.
- **Registered User:** Manage their own profile and reviews, submit wedding inquiries, and view their own inquiry history.
- **Manager:** View and process wedding inquiries when granted the `view_weddinginquiry` and `change_weddinginquiry` permissions.
- **Administrator:** Manage application data, users, groups, and permissions through the Django administration interface, subject to assigned permissions. Superusers have full access.

Content management permissions can be assigned through Django's built-in user and group permission system.

## 🛠️ Technologies

- Python
- Django
- Django REST Framework
- PostgreSQL
- Celery
- Redis
- Mailjet (SMTP Email Service)
- Pillow
- python-dotenv
- django-ratelimit
- Django TestCase & Model Bakery
- HTML5
- CSS3
- Django Template Language (DTL)
- Git & GitHub

## 🚀 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/nikolaygrakow/Dream-Weddings.git
cd Dream-Weddings
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

On Windows (Command Prompt):

```cmd
.venv\Scripts\activate
```

On Linux/macOS:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure PostgreSQL, Redis, and environment variables

Make sure PostgreSQL and Redis are installed and running, and create a PostgreSQL database for the project. Redis is required for the Celery message broker and the application cache used for rate limiting.

Create a `.env` file in the project root with the following configuration:

```env
# App
SECRET_KEY=your_django_secret_key
DEBUG=True

# Database credentials
DB_NAME=your_database_name
DB_USER=your_postgresql_username
DB_PASSWORD=your_postgresql_password
DB_HOST=localhost

# Email configuration (Mailjet SMTP)
EMAIL_HOST=in-v3.mailjet.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your_mailjet_api_key
EMAIL_HOST_PASSWORD=your_mailjet_secret_key
DEFAULT_FROM_EMAIL=your_verified_email@example.com
CONTACT_EMAIL=your_contact_email@example.com

# Celery and Redis
CELERY_BROKER_URL=redis://localhost:6379/0
REDIS_CACHE_URL=redis://localhost:6379/1
```

Replace the placeholder values with your local configuration and valid Mailjet SMTP credentials. Use your Mailjet API key and secret key for SMTP authentication, and a verified sender address for `DEFAULT_FROM_EMAIL`.

The `.env` file must not be committed to version control. Keep credentials and secret keys private. The configuration above is intended for local development only.

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Create a superuser

```bash
python manage.py createsuperuser
```

The administration interface is available at **http://127.0.0.1:8000/admin/** after starting the development server.

To configure an inquiry manager, create a group in the Django administration interface, assign the `view_weddinginquiry` and `change_weddinginquiry` permissions, and add the desired user to the group.

### 7. Start the Celery worker

In a separate terminal with the virtual environment activated, run:

```bash
celery -A weddingProject worker --loglevel=info
```

For local development on Windows, the solo pool can be used:

```bash
celery -A weddingProject worker --loglevel=info --pool=solo
```

Keep Redis and the Celery worker running to process background email tasks.

### 8. Start the development server

```bash
python manage.py runserver
```

Open **http://127.0.0.1:8000/** in your browser.

## 📁 Project Structure

```text
Dream-Weddings/
├── accounts/             # Authentication and user profiles
├── api/                  # REST API endpoints and serializers
├── common/               # Shared functionality and contact form
├── inquiries/            # Wedding inquiry management
├── services/             # Wedding service management
├── weddings/             # Packages, reviews and real wedding galleries
├── weddingProject/       # Project settings, URLs and Celery configuration
├── templates/            # HTML templates
├── static/               # CSS and static assets
├── media/                # Uploaded images (local)
├── manage.py
├── demo_data.json
├── requirements.txt
└── README.md
```

The application is organized into six Django apps, separating authentication, catalog management, inquiries, API functionality, and shared features.

## 🌐 REST API

The project provides read-only REST API endpoints implemented with Django REST Framework.

| Method | Endpoint | Access | Description |
| --- | --- | --- | --- |
| GET | `/api/weddings/` | Public | List wedding packages |
| GET | `/api/weddings/<pk>/` | Public | Retrieve a wedding package |
| GET | `/api/services/` | Public | List wedding services |
| GET | `/api/inquiries/` | Authenticated | List the current user's inquiries |

The inquiry endpoint requires authentication and restricts results to the authenticated user's own inquiries.

## ⚙️ Asynchronous Tasks

Celery and Redis are used to process background email notifications without blocking the corresponding web requests.

- Wedding inquiry approval notifications.
- Wedding inquiry rejection notifications.
- Password change notifications.
- Notifications after successful password resets.
- Contact form email delivery.

Inquiry status and password change notification tasks are scheduled using `delay_on_commit()` to ensure they are dispatched after successful database commits. The initial password reset link is sent through Django's password reset functionality.

## 🧪 Automated Tests

The project contains **20 automated tests** implemented using Django's testing framework, Model Bakery, and mocking where appropriate.

| Application | Tests | Coverage |
| --- | ---: | --- |
| accounts | 7 | Registration, authentication, profile access and password notification task |
| inquiries | 8 | Permissions, date validation, inquiry creation, approval, status restrictions and email task |
| weddings | 3 | Wedding image requirements and real wedding date validation |
| common | 2 | Contact form validation |
| **Total** | **20** | |

Run the test suite with:

```bash
python manage.py test
```

Configure the environment variables and ensure the database user has permission to create a test database. Background task dispatch is mocked where appropriate; these tests do not require a running Celery worker or verify live SMTP delivery.

## 🛡️ Security

- Django authentication and password hashing.
- Built-in password validators and unique email addresses.
- Permission-based access to content and inquiry management.
- Ownership checks for personal inquiries, profiles, and review modifications.
- CSRF protection through Django middleware.
- Contact form rate limiting (five POST requests per minute per IP address).
- Server-side form and model validation.
- Environment-based configuration for sensitive credentials.

Production-specific security settings will be finalized during deployment.

## 📦 Demo Data

The repository contains a legacy `demo_data.json` fixture with three wedding packages, eight services, and four sample reviews from the Django Basics version.

The fixture requires an update before it can be loaded into the Advanced version because reviews now reference registered users instead of storing an author name directly.

Until the fixture is updated, create sample services, wedding packages, and real weddings through the application or Django administration interface.

## 🚢 Deployment

Production deployment is currently pending. The live application URL, production configuration, and deployment instructions will be added once deployment is completed.

## 🔮 Future Improvements

- Additional automated tests for REST API endpoints and service management.
- Expanded inquiry filtering and search options.

## 👨‍💻 Author

Developed by **Nikolay Grakov** as part of the **SoftUni Python Web – Django Basics and Django Advanced** courses.
