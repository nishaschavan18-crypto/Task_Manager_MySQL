# Task Manager — Django + MySQL

## Database configuration
This project is configured for the MySQL 8.4 service on port **3307** and database **task_manager_db**.
The root password is read from `.env`; it is not stored in the project.

## Windows PowerShell setup

1. Extract this ZIP.
2. Open PowerShell in the extracted `Task_Manager_MySQL` folder.
3. Create and activate a virtual environment:

```powershell
py -m venv venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

4. Install packages:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

5. Copy `.env.example` to `.env`:

```powershell
Copy-Item .env.example .env
notepad .env
```

In `.env`, replace `YOUR_MYSQL_ROOT_PASSWORD` with the password you created for MySQL root. Keep `DB_PORT=3307`. Save and close Notepad. Do not share your password.

6. Ensure the Windows service `MySQL84` is running. The database `task_manager_db` should already exist. If it does not, log in using `mysql -u root -p -P 3307` and run:

```sql
CREATE DATABASE task_manager_db CHARACTER SET utf8mb4;
```

7. Create tables and start Django:

```powershell
python manage.py check
python manage.py makemigrations tasks
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/

## Features
- Create, list, edit and delete tasks
- Pending / In Progress / Completed status
- High / Medium / Low priority
- Optional due date
- Search by task title/description
- Filter by status and priority
- Django REST Framework CRUD API at `/api/tasks/`
- Django admin at `/admin/`

To create an admin login:

```powershell
python manage.py createsuperuser
```

## API examples
- `GET /api/tasks/`
- `POST /api/tasks/`
- `GET /api/tasks/1/`
- `PATCH /api/tasks/1/`
- `DELETE /api/tasks/1/`
- Search: `/api/tasks/?search=django`
- Filter: `/api/tasks/?status=Pending&priority=High`

Note: This is a development setup. Set `DEBUG=False`, a secure secret key and proper allowed hosts before production use.
