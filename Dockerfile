# Use an official Python runtime with Debian 11 (bullseye) base image
FROM python:3.9-slim-bullseye

# Set environment variables
ENV PYTHONUNBUFFERED=1 \
    DEBUG=False \
    PORT=8000

# Set the working directory in the container
WORKDIR /code

# Copy the requirements file first for better layer caching
COPY requirements.txt /code/

# Use reliable mirrors: main + security explicitly
RUN echo "deb http://ftp.us.debian.org/debian bullseye main" > /etc/apt/sources.list && \
    echo "deb http://security.debian.org/debian-security bullseye-security main" >> /etc/apt/sources.list && \
    echo "deb http://ftp.us.debian.org/debian bullseye-updates main" >> /etc/apt/sources.list && \
    apt-get update && apt-get install -y --no-install-recommends gnupg2 curl && \
    curl https://packages.microsoft.com/keys/microsoft.asc | gpg --dearmor > /usr/share/keyrings/microsoft.gpg && \
    echo "deb [arch=amd64 signed-by=/usr/share/keyrings/microsoft.gpg] https://packages.microsoft.com/debian/11/prod bullseye main" > /etc/apt/sources.list.d/mssql-release.list && \
    apt-get update && ACCEPT_EULA=Y apt-get install -y --no-install-recommends --fix-missing \
        msodbcsql17 \
        unixodbc-dev \
    && apt-get clean && rm -rf /var/lib/apt/lists/*


# Install Python dependencies
RUN pip install --no-cache-dir pyodbc
RUN pip install --no-cache-dir -r requirements.txt
RUN pip install --no-cache-dir gunicorn

# Copy the full project code into the container
COPY . /code/

# Collect static files (for Django apps)
RUN python manage.py collectstatic --no-input

# Expose the port the app runs on
EXPOSE ${PORT}

# Start the app with gunicorn
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "PowerCampusApi.wsgi"]
