# BookVault – Book Management System

BookVault is a Django-based web application that allows users to browse, search, filter, and view books. Authenticated users can add books, while editing and deleting operations are protected through role-based and permission-based access control.

The project demonstrates Django Class-Based Views (CBVs), pagination, authentication, authorization, form handling, and Django's messaging framework.

## Features

### 1. Book Management
- Display a list of available books.
- View detailed information about individual books.
- Add new books through a form.
- Edit existing book information.
- Delete books with proper permission checks.
- Automatically associate newly added books with the logged-in user.

### 2. Search and Filtering
- Search books by title.
- Case-insensitive search support.
- Filter books by genre:
  - Tech
  - Fiction
  - History
- Combine title search and genre filtering.
- Preserve search terms and selected genres when navigating between pages.

### 3. Pagination
- Display two books per page.
- Show the total number of matching books.
- Display the current range of books being shown.
- Maintain continuous row numbering across pages.
- Provide First, Previous, Next, and Last navigation links.
- Preserve search and filter parameters during pagination.
- Handle invalid page numbers appropriately.

### 4. Authentication and Authorization

The application uses Django's built-in authentication and permission system.

**Book Creation**
- Only authenticated users can add books.
- The currently logged-in user is automatically assigned as the book's owner.
- A success message is displayed after successfully adding a book.

**Book Editing**
- Staff users can edit any book.
- Normal users can edit only the books they have added.
- Books without an assigned owner can only be edited by staff.
- Unauthorized editing attempts return HTTP 403 Forbidden.

**Book Deletion**
- Deletion requires the `books.delete_book` permission.
- Book ownership alone does not grant deletion permission.
- Users without the required permission cannot delete books.

### 5. Django Messages
The application uses Django's messaging framework to provide feedback after successful operations.

Examples:
- Book added successfully.
- Book updated successfully.
- Book deleted successfully.

## Technologies Used

- **Python** – Backend programming language.
- **Django** – Web framework.
- **SQLite** – Database.
- **HTML5** – Page structure.
- **CSS3** – Styling.
- **Django Class-Based Views** – Application view architecture.
- **Django ModelForms** – Book creation and editing forms.
- **Django Authentication System** – User login and access control.

## Project Structure

```text
vault/
│
├── vault/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── books/
│   ├── migrations/
│   ├── templates/
│   │   └── books/
│   │       ├── book_list.html
│   │       ├── book_detail.html
│   │       ├── book_form.html
│   │       └── book_confirm_delete.html
│   │
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── templates/
│   ├── base.html
│   ├── registration/
│   │   └── login.html
│   └── partials/
│       └── pagination.html
│
├── manage.py
└── db.sqlite3
```

## Book Model

The application uses a `Book` model with the following fields:

| Field | Description |
|---|---|
| title | Title of the book |
| author | Author of the book |
| genre | Book category (Tech, Fiction, History) |
| rating | Book rating |
| is_available | Availability status |
| added_by | User who added the book |

Books are ordered by rating in descending order, followed by title in ascending order.

## Application URLs

| URL | Name | Description |
|---|---|---|
| `/books/` | `book_list` | Display available books |
| `/books/<pk>/` | `book_detail` | View book details |
| `/books/add/` | `book_add` | Add a new book |
| `/books/<pk>/edit/` | `book_edit` | Edit a book |
| `/books/<pk>/delete/` | `book_delete` | Delete a book |
| `/accounts/login/` | `login` | User login |

## Class-Based Views

The application uses Django's generic class-based views:

| View | Django Class | Purpose |
|---|---|---|
| BookListView | ListView | Display, search, filter, and paginate books |
| BookDetailView | DetailView | Display individual book details |
| BookCreateView | CreateView | Create new books |
| BookUpdateView | UpdateView | Update existing books |
| BookDeleteView | DeleteView | Delete books |

Access control is implemented using Django's authentication and authorization mixins, including:

- `LoginRequiredMixin`
- `UserPassesTestMixin`
- `PermissionRequiredMixin`
- `SuccessMessageMixin`

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd vault
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/macOS:**
```bash
source venv/bin/activate
```

### 3. Install Django

```bash
pip install django
```

### 4. Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create a Superuser

```bash
python manage.py createsuperuser
```

### 6. Run the Development Server

```bash
python manage.py runserver
```

Open the application in your browser:

```text
http://127.0.0.1:8000/
```

## Learning Objectives

This project demonstrates practical implementation of:

- Django Class-Based Views.
- Generic views and their attributes and methods.
- QuerySet filtering and case-insensitive searching.
- GET request handling.
- Pagination and query parameter preservation.
- Django authentication and authorization.
- Custom permission checks.
- Ownership-based access control.
- ModelForms and form validation.
- Success messages and redirects.
- HTTP response status codes (200, 302, 403, and 404).

---

**Project:** BookVault  
**Framework:** Django  
**Category:** Web Development / Book Management System