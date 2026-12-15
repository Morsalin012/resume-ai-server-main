# UniLink Resume AI Server

The Django REST API backend for UniLink, a resume and job-circular platform. It provides JWT and cookie-based authentication, user profiles, PDF-to-profile extraction, CV application tracking, post and category feeds, notifications, and Gemini-powered profile and application feedback.

## Features

- Djoser account registration, activation, password reset, and social-provider authentication
- JWT authentication using the `access` and `refresh` cookies or bearer tokens
- User profiles with experience, education, skills, projects, certifications, and more
- PDF resume parsing and AI-assisted profile generation
- Job/circular posts, categories, applications, statuses, and feedback
- Profile summaries and candidate rejection/improvement reports
- User notifications and a Django admin interface

## Technology stack

- Python
- Django 5
- Django REST Framework
- Djoser and Simple JWT
- SQLite
- Google Generative AI
- PyPDF2

## Prerequisites

- Python 3.10 or newer
- `pip`
- A virtual-environment tool such as `venv`
- A valid Google Gemini API key for the AI features

## Local setup

1. Clone the repository and enter the project directory:

   ```powershell
   git clone <repository-url>
   cd resume-ai-server-main
   ```

2. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. Install dependencies:

   ```powershell
   python -m pip install --upgrade pip
   python -m pip install -r requirements.txt
   ```

4. Create a local environment file:

   ```powershell
   Copy-Item .env.example .env.local
   ```

   Update `.env.local` with local values before starting the server.

5. Apply migrations:

   ```powershell
   python manage.py migrate
   ```

6. Create an administrator account:

   ```powershell
   python manage.py createsuperuser
   ```

7. Start the development server:

   ```powershell
   python manage.py runserver
   ```

The API is available at `http://127.0.0.1:8000/`, and the admin interface is at `http://127.0.0.1:8000/admin/`.

## Environment variables

The project loads `.env.local` from the project root. `.env.example` contains the supported example values:

| Variable | Description | Example |
| --- | --- | --- |
| `DJANGO_SECRET_KEY` | Django secret signing key; use a strong unique value in production | `replace-with-a-random-secret` |
| `DEBUG` | Enables Django debug mode (`True` or `False`) | `True` |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated allowed host names | `127.0.0.1,localhost` |
| `DOMAIN` | Frontend domain used in activation and password-reset links | `localhost:3000` |
| `SITE_NAME` | Site name used in account emails | `UniLink` |
| `EMAIL_HOST_USER` | Gmail account used to send account emails | `example@gmail.com` |
| `EMAIL_HOST_PASSWORD` | Gmail app password | `your-app-password` |
| `AUTH_COOKIE_SECURE` | Sets the Secure flag on authentication cookies (`True` or `False`) | `False` |
| `CORS_ALLOWED_ORIGINS` | Comma-separated frontend origins; if omitted, localhost origins are used | `http://localhost:3000,http://127.0.0.1:3000` |

## API overview

All routes are rooted under `/api/` unless noted otherwise.

### Authentication and users

| Route | Description |
| --- | --- |
| `/api/users/` | Djoser registration and account endpoints |
| `/api/jwt/create/` | Obtain access and refresh JWT cookies |
| `/api/jwt/refresh/` | Refresh the access token |
| `/api/jwt/verify/` | Verify the current access token |
| `/api/logout/` | Clear authentication cookies |
| `/api/o/<provider>/` | Social-provider authentication |
| `/api/user/?user_id=<id>` | Retrieve a user account |
| `/api/profile/?u=<id-or-username>` | Retrieve a public user profile |
| `/api/pdftoprofile/` | Upload a PDF resume to generate or update a profile |
| `/api/notifications/` | Retrieve notifications |
| `/api/notifications/unread/` | Get unread notification count |
| `/api/notifications/clear/` | Clear all notifications |

### CV applications

| Route | Description |
| --- | --- |
| `/api/cv/apply/` | Apply to a job post |
| `/api/cv/list/?post=<id>` | List applications for a post |
| `/api/cv/jobs/` | List jobs the current user applied to |
| `/api/cv/jobs/feedback/` | Retrieve application feedback |
| `/api/cv/summary/?u=<id-or-username>` | Retrieve a profile and AI summary |
| `/api/cv/update-cv/` | Update an application status |

### Posts and categories

| Route | Description |
| --- | --- |
| `/api/post/create/` | Create a post or job circular |
| `/api/post/user-posts/` | Retrieve posts created by the current user |
| `/api/post/feed/` | Retrieve the post feed |
| `/api/post/category/?slung=<slug>` | Retrieve a category |
| `/api/post/category/create/` | Create a category |
| `/api/post/category-list/` | List categories |
| `/api/post/category-posts/?slung=<slug>` | Retrieve posts in a category |

## Authentication behavior

The API accepts an access token from the `access` HTTP-only cookie or an `Authorization: Bearer <token>` header. Login and social authentication set HTTP-only access and refresh cookies. Set `AUTH_COOKIE_SECURE=True` when serving over HTTPS.

Most API routes inherit the authenticated default permission from Django REST Framework, while some public reads explicitly allow anonymous access.

## Security notice

Do not commit secrets or API keys. Use `.env.local` for local credentials and environment variables or a secret manager in production. Before deploying, generate and set a unique `DJANGO_SECRET_KEY`, restrict `DJANGO_ALLOWED_HOSTS` and `CORS_ALLOWED_ORIGINS`, enable HTTPS, and set `AUTH_COOKIE_SECURE=True`.

## Tests

Run the Django test suite:

```powershell
python manage.py test
```

Check for model and configuration issues:

```powershell
python manage.py check
```

## Project structure

```text
resume-ai/
  settings.py       Project configuration
  urls.py           Top-level API routes
users/              Accounts, profiles, authentication, and notifications
cv/                 Resume applications and AI feedback
post/               Posts, categories, comments, and feed models
helpers/            Shared date, file, string, and validation helpers
templates/          Django templates
docs/               Additional setup notes
sampleDB/           Example SQLite database and notes
```

## Related resources

- [Django REST Framework](https://www.django-rest-framework.org/)
- [Djoser](https://djoser.readthedocs.io/en/latest/getting_started.html)
- [Django REST Framework Simple JWT](https://django-rest-framework-simplejwt.readthedocs.io/en/latest/)

