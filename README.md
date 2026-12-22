# LogNest
![alt text](image.png)
**LogNest** is a lightweight log aggregation and analysis platform built with Django. It provides a centralized solution for collecting, storing, and analyzing application logs through a REST API.

LogNest helps developers monitor application activity, identify errors, and gain insights into application behavior from a centralized dashboard.

## Features

- **REST API Log Ingestion** — Collect application logs through HTTP REST API endpoints.
- **API Key Authentication** — Secure API access using application-specific API keys.
- **Log Aggregation** — Centralize logs from multiple applications in one place.
- **Log Analyzer** — Analyze collected logs to identify recurring errors and patterns.
- **Dashboard** — Monitor applications and explore collected logs through a web interface.

## Tech Stack

- Python
- Django
- SQLite
- Bootstrap 5
- REST API

## Getting Started

Follow these steps to run LogNest locally.

### 1. Clone the Repository

```bash
git clone <repository-url>
cd LogNest
```

### 2. Activate Virtual Environment

Make sure your Python virtual environment is activated before installing dependencies.

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply Database Migrations

```bash
python manage.py migrate
```

### 5. Create an Administrator Account

```bash
python manage.py createsuperuser
```

Follow the prompts to configure your administrator credentials.

### 6. Run the Development Server

```bash
python manage.py runserver
```

Once the server is running, open the following URL in your browser:

```text
http://127.0.0.1:8000/
```

## API Integration

LogNest provides REST API endpoints for integrating external applications.

To submit logs, applications must authenticate using an API key and send log data in JSON format.

Example request:

```http
POST /api/v1/logs/ingest/
Authorization: Bearer YOUR_API_KEY
Content-Type: application/json
```

For endpoint details, request formats, and integration examples, refer to the API Documentation available in the LogNest dashboard.

## Project Status

LogNest is currently under development. Features and API specifications may change as the project evolves.

## License

License information will be added soon.