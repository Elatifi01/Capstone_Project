# SkillTracker - Week 1 Progress

A Django web application for tracking personal learning progress and skills development.

## 🚀 Current Features (Week 1 - Foundation)
- ✅ User registration and authentication system
- ✅ Skills management (Create, Read, Update, Delete)
- ✅ Basic dashboard with navigation
- ✅ Responsive design with Bootstrap
- ✅ Admin interface for data management

## 🔄 Coming Next (Week 2-5)
- 📈 Progress tracking functionality (Week 2)
- 🎯 Goal setting and management (Week 2)
- 📖 Learning resources organization (Week 3)
- 🔗 REST API development (Week 4)
- 📊 Advanced analytics dashboard (Week 5)

## 🛠️ Tech Stack
- Django 5.2.4
- SQLite (development database)
- Bootstrap 5.1.3
- Python 3.13

## 📦 Installation & Setup
```bash
# Clone the repository
git clone https://github.com/your-username/skilltracker.git
cd skilltracker

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run database migrations
python manage.py migrate

# Create admin user
python manage.py createsuperuser

# Start development server
python manage.py runserver
```

## 📋 Models Implemented (Week 1)
- **UserProfile**: Extended user model with additional fields
  - skill_level (beginner/intermediate/advanced/expert)
  - profile_picture
  - bio
- **Skill**: Learning skills catalog
  - name, category, difficulty
  - Frontend, Backend, Mobile, Data Science, DevOps, Design categories

## 🌐 Available URLs
- `/` - Homepage/Dashboard
- `/accounts/register/` - User registration
- `/accounts/login/` - User login
- `/accounts/logout/` - User logout
- `/skills/` - Skills list
- `/skills/create/` - Add new skill
- `/admin/` - Django admin interface

## 📁 Project Structure
```
skilltracker/
├── manage.py
├── requirements.txt
├── skilltracker/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── accounts/
│   ├── models.py (UserProfile)
│   ├── views.py
│   ├── forms.py
│   └── urls.py
├── tracker/
│   ├── models.py (Skill only)
│   ├── views.py
│   ├── urls.py
│   └── admin.py
└── templates/
    ├── base.html
    ├── accounts/
    └── tracker/
```

## 🎯 Week 1 Achievements
This represents a solid foundation with:
- ✅ Working authentication system
- ✅ One complete CRUD model (Skills)
- ✅ Basic UI with Bootstrap
- ✅ Proper Django project structure
- ✅ Database migrations
- ✅ Admin interface

## 🔄 Development Progress
- **Week 1**: Foundation & Skills ✅
- **Week 2**: Progress tracking & Goals (Coming next)
- **Week 3**: Learning resources & Enhanced UI
- **Week 4**: REST API development
- **Week 5**: Polish, testing & deployment

*This is what a realistic Week 1 deliverable should look like for a 5-week Django project!*
