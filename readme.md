# 🗨️ Discussion Board Project

A web-based discussion board built using Django where users can create boards, post topics, and engage in discussions.

## 🚀 Features

- User authentication (Sign up, Login, Logout)
- Create and browse discussion boards
- Create topics inside boards
- Post replies to topics
- View count tracking per topic
- Pagination for topics and posts
- Clean and responsive UI (Bootstrap)

## 📸 Screenshot

### 🏠 Home Page
![Home Page](screenshots/discussion-board.png)

### Login Page
![Login Page](screenshots/login.png)

### Topics Page
![Topics Page](screenshots/Topics-page.png) 

### New Topic
![New Topic](screenshots/new-topic.png)

### Posts Page
![Posts Page](screenshots/posts-page.png)

### New Post
![New Topic](screenshots/new-post.png)

## 🛠️ Tech Stack

- Backend: Django (Python)
- Frontend: HTML, CSS, Bootstrap
- Database: Postgrsql
- Libraries: Jazzmin (for admin-panel) & widget_tweaks (for forms)

## ⚙️ Installation

- Clone the repository:
```
git clone https://github.com/your-username/discussion-board.git
   ```
```
cd discussion-board
  ```
- Create virtual environment:
```
python3 -m venv venv
  ```
```  
source venv/bin/activate
```   
```
venv\Scripts\activate 
```    
- Install dependencies:
```
pip install -r requirements.txt
```
 Run migrations:
 ```
python3 manage.py migrate
```
- Create superuser:
```
python3 manage.py createsuperuser
```
- Run the server:
```
 python manage.py runserver
 ```
- Open in browser:
  http://127.0.0.1:8000/

## 🧠 Key Concepts Used

- Class-Based Views (CBV) & Function-Based Views (FBV)
- Django Authentication System
- Pagination with ListView
- Sessions (for tracking topic views)
- URL routing and reverse_lazy
- Template inheritance and includes

