# Django Shop

The project is fully dockerized and can be run using Docker Compose.
The Django web application is accessible via the browser and is implemented in Persian (Farsi).

![View Site](static/img/view-site.png)
![View Site 1](static/img/view-site-1.png)
![View Site 2](static/img/view-site-2.png)


---
## Technologies
- Python 3.12
- Django
- PostgreSQL
- Docker & Docker Compose

---
## Features
- User authentication and management using Django (registration, login, password reset)
- The user activation code is sent to the simple_shop container logs
- Complete product management system
- Article/blog section
- Search functionality
- Shopping cart system
- Contact Us section
- Core app for homepage and common site features

---
## Running the Project

#### Open Docker Desktop

#### Open CMD
```bash
cd Desktop
```

```bash
git clone https://github.com/Amirk22/SimpleShop
```

```bash
cd SimpleShop
```

```bash
docker-compose up -d --build
```
---
## Access the Application
Once the containers are running successfully, you can access the project via your browser :
- Main Website: http://localhost:8000
- Django Admin Panel: http://localhost:8000/admin/
---
## Default Credentials
If you want to log in to the admin panel or test the registered data (loaded from data.json), use the following default credentials:

- Username: admin
- Password: 123
