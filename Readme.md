# Student Management System

A web-based Student Management System built using Python, Django, Django REST Framework, and PostgreSQL. The application provides a web interface and REST APIs to manage student records, teachers, courses, and student profiles.

## Features

- Add, view, update, and delete student records.
- Manage teachers and courses.
- Establish ForeignKey, OneToOneField, and ManyToManyField relationships.
- Search and paginate student records.
- REST APIs for student CRUD operations.
- Token-based authentication and permission controls.
- Input validation and error handling.
- Automated API testing using Django REST Framework's APITestCase.

## Technologies Used

- **Language:** Python
- **Backend:** Django, Django REST Framework
- **Database:** PostgreSQL
- **API Testing:** Postman
- **Automated Testing:** APITestCase
- **Version Control:** Git and GitHub

## Installation and Setup

1. Clone the repository:

   `git clone YOUR_REPOSITORY_URL`

2. Navigate to the project directory:

   `cd myproject`

3. Create and activate a virtual environment:

   `python -m venv .venv`

   Windows PowerShell:

   `.venv\Scripts\Activate.ps1`

4. Install dependencies:

   `pip install -r requirements.txt`

5. Create a `.env` file in the project root and configure:

   ```env
   SECRET_KEY=your-secret-key
   DEBUG=True
   DB_NAME=student_management
   DB_USER=postgres
   DB_PASSWORD=your-database-password
   DB_HOST=127.0.0.1
   DB_PORT=5432
   ```

6. Run database migrations:

   `python manage.py migrate`

7. Start the development server:

   `python manage.py runserver`

8. Open `http://127.0.0.1:8000/` in your browser.

## Running Tests

Run the automated tests using:

`python manage.py test students`

## Security

- Environment variables are stored in `.env`.
- Secret keys and database credentials should not be committed to GitHub.
- The `.env` file is excluded through `.gitignore`.


## Screenshots

### Student Management

**Student List**

![Student List](screenshots/student-list.png)

**Registration Form**

![Registration Form](screenshots/registration.png)

**Edit Student**

![Edit Student](screenshots/edit-student.png)

**Delete Student**

![Delete Student](screenshots/delete-student.png)

**Search and Pagination**

![ Search](screenshots/search.png)

![ Pagination](screenshots/pagination.png)

### REST API – Postman

**GET Request**

![GET API](screenshots/api-get.png)

**POST Request**

![POST API](screenshots/api-post.png)

**PUT Request**

![PUT API](screenshots/api-put.png)

**PATCH Request**

![PATCH API](screenshots/api-patch.png)

**DELETE Request**

![DELETE API](screenshots/api-delete.png)

**Validation Error**

![Validation Error](screenshots/api-validation-error.png)

