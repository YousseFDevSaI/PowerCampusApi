# PowerCampus API

A comprehensive REST API for PowerCampus management system built with Django REST Framework and professional Swagger documentation.

## 🚀 Features

-   **Student Management**: Retrieve student information, sections, and grades
-   **Academic Period Management**: Get current academic year and term information
-   **Section Management**: Access course sections and events
-   **Grade Management**: Retrieve student academic performance
-   **Professional API Documentation**: Interactive Swagger UI and ReDoc

## 📚 API Documentation

### Access Points

-   **Main Documentation**: http://localhost:8000/
-   **Swagger UI**: http://localhost:8000/api/docs/
-   **ReDoc**: http://localhost:8000/api/redoc/
-   **OpenAPI Schema**: http://localhost:8000/api/schema/

### API Endpoints

#### Student Endpoints

-   `POST /student/get-student-id/` - Get student ID by email
-   `POST /student/get-student-sections/` - Get student's enrolled sections
-   `POST /student/get-section-events/` - Get section events and assignments
-   `POST /student/get-student-grades/` - Get student's academic grades

#### General Endpoints

-   `GET /general/get-current-period/` - Get current academic period

## 🛠️ Installation & Setup

### Prerequisites

-   Python 3.8+
-   Django 4.1.6
-   SQL Server (for database)

### Installation Steps

1. **Clone the repository**

    ```bash
    git clone <repository-url>
    cd PowerCampusApi
    ```

2. **Create virtual environment**

    ```bash
    python -m venv env
    # On Windows
    env\Scripts\activate
    # On macOS/Linux
    source env/bin/activate
    ```

3. **Install dependencies**

    ```bash
    pip install -r requirments.txt
    ```

4. **Configure database**
   Update the database settings in `PowerCampusApi/settings.py` with your SQL Server credentials.

5. **Run migrations**

    ```bash
    python manage.py migrate
    ```

6. **Start the development server**
    ```bash
    python manage.py runserver
    ```

## 📖 Using the API Documentation

### Swagger UI Features

-   **Interactive Testing**: Try out API endpoints directly from the documentation
-   **Request/Response Examples**: See example requests and responses
-   **Authentication**: Configure authentication for protected endpoints
-   **Schema Validation**: Automatic validation of request/response schemas

### API Authentication

The API uses Django REST Framework authentication. For testing purposes, you can:

1. Use the Django admin interface to create users
2. Use session authentication for browser-based testing
3. Use basic authentication for programmatic access

### Example API Calls

#### Get Student ID

```bash
curl -X POST "http://localhost:8000/student/get-student-id/" \
     -H "Content-Type: application/json" \
     -d '{"email": "student@university.edu"}'
```

#### Get Current Period

```bash
curl -X GET "http://localhost:8000/general/get-current-period/"
```

## 🔧 Development

### Project Structure

```
PowerCampusApi/
├── PowerCampusApi/          # Main project settings
├── student/                 # Student-related API endpoints
├── general/                 # General system endpoints
├── manage.py               # Django management script
├── requirments.txt         # Python dependencies
└── README.md              # This file
```

### Adding New Endpoints

1. Create your view in the appropriate app (`student/` or `general/`)
2. Add Swagger documentation using `@extend_schema` decorator
3. Add URL patterns in the app's `urls.py`
4. Test the endpoint through Swagger UI

### Customizing Documentation

The Swagger documentation is configured in `PowerCampusApi/settings.py` under `SPECTACULAR_SETTINGS`. You can customize:

-   API title and description
-   Contact information
-   Server configurations
-   UI themes and settings
-   Response examples

## 🚀 Deployment

### Production Considerations

1. Set `DEBUG = False` in settings
2. Configure proper database credentials
3. Set up static file serving
4. Configure CORS settings for your domain
5. Set up proper authentication and permissions

### Environment Variables

Consider using environment variables for sensitive settings:

```python
import os

SECRET_KEY = os.environ.get('SECRET_KEY')
DATABASE_PASSWORD = os.environ.get('DATABASE_PASSWORD')
```

## 📞 Support

For technical support or questions about the API:

-   Email: support@powercampus.com
-   Documentation: https://docs.powercampus.com
-   API Status: Check the health endpoint

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

**PowerCampus API** - Empowering educational institutions with modern API solutions.
