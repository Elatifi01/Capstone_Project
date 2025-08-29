# SkillTracker - Personal Learning Progress Tracker

A Django web application designed to help users track their learning journey, set goals, and monitor progress across various skills.

## 🌟 Features

###  Authentication System
- User registration and login/logout functionality
- Custom user model with extended profile information
- Profile picture upload and skill level tracking
- User biography and profile management

###  Core Models
- **UserProfile**: Extended user model with profile picture, skill level, and bio
- **Skill**: Categorized skills with difficulty levels (Frontend, Backend, Mobile, Data Science, etc.)
- **ProgressEntry**: Daily/weekly progress tracking with hours logged and descriptions
- **Goal**: Goal setting with deadlines and completion status
- **LearningResource**: Organize learning materials (videos, articles, courses, documentation)

###  Dashboard & Analytics
- Comprehensive dashboard showing learning statistics
- Total skills available and hours logged
- Goals completed vs. pending
- Recent progress activity (last 7 days)
- Upcoming deadline alerts
- Quick action buttons for common tasks

###  Admin Interface
- Full Django admin integration for all models
- Advanced filtering by skill difficulty, category, and goal status
- Bulk actions for goal completion management
- Search functionality across users, skills, and resources

##  Technology Stack

- **Backend**: Django 5.2.4
- **Frontend**: Bootstrap 5.1.3 + Font Awesome 6.0
- **Database**: SQLite (default Django)
- **Authentication**: Django's built-in auth system with custom user model
- **File Handling**: Pillow for image processing

## Getting Started

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Installation & Setup

1. **Clone or navigate to the project directory**
   ```bash
   cd app
   ```

2. **Install required dependencies**
   ```bash
   pip install django pillow
   ```

3. **Run database migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Create a superuser account**
   ```bash
   python manage.py createsuperuser
   ```

5. **Start the development server**
   ```bash
   python manage.py runserver
   ```

6. **Access the application**
   - Main application: http://127.0.0.1:8000/
   - Admin interface: http://127.0.0.1:8000/admin/

## 📱 Usage Guide

### For Regular Users:
1. **Register** a new account or **login** with existing credentials
2. **Dashboard**: View your learning statistics and recent activity
3. **Skills**: Browse available skills or add new ones
4. **Progress**: Log daily/weekly learning progress with hours and descriptions
5. **Goals**: Set learning goals with deadlines and track completion
6. **Resources**: Organize learning materials and mark them as completed
7. **Profile**: Update your profile information and skill level

### For Administrators:
1. Access the admin panel at `/admin/`
2. Manage users, skills, progress entries, goals, and resources
3. Use filtering and search to find specific records
4. Perform bulk actions on goals (mark completed/incomplete)

## Key URLs

- `/` - Dashboard (main page)
- `/accounts/login/` - User login
- `/accounts/register/` - User registration
- `/accounts/profile/` - User profile management
- `/skills/` - Skills list and management
- `/progress/` - Progress tracking
- `/goals/` - Goal setting and tracking
- `/resources/` - Learning resources
- `/admin/` - Django admin interface

##  Model Relationships

```
UserProfile (Custom User)
├── ProgressEntry (One-to-Many)
├── Goal (One-to-Many)
└── LearningResource (One-to-Many)

Skill
├──ProgressEntry (One-to-Many)
├── Goal (One-to-Many)
└── LearningResource (One-to-Many)
```
##  Development

### Project Structure
```
skilltracker/
├── accounts/          # User authentication app
├── tracker/           # Main tracking functionality
├── templates/         # HTML templates
├── media/            # User uploaded files
└── skilltracker/     # Project settings
```

### Key Features in Development:
- Responsive design with Bootstrap
- Form validation and error handling
- User-specific data filtering
- Date-based progress tracking
- Goal deadline management
- Resource categorization

## Future Enhancements

- Progress visualization with charts
- Skill recommendation system
- Learning streaks and achievements
- Social features (sharing progress)
- Export progress reports
- Mobile app development
- Integration with external learning platforms




