# Registration Using Django

A modern, fully-featured user registration and management system built with Django 5.1. Features a beautiful, responsive UI with smooth animations and complete CRUD operations.

## Features

✨ **User Registration**
- Clean, modern registration form with real-time validation
- Input validation (name, email, age requirements)
- Toast notifications for user feedback
- iOS-style system font for native feel

✏️ **Edit Users**
- Update user information with pre-filled forms
- Smooth form transitions and animations
- Validation on form submission

🗑️ **Delete Users**
- Safe deletion with confirmation page
- Warning message to prevent accidental deletes
- Visual feedback for dangerous actions

🔍 **Search & Filter**
- Search users by name or email
- Real-time filtering
- Display search results with indicators

📊 **User Dashboard**
- View all registered users in a styled table
- Display user statistics (total count)
- Action buttons for quick access to edit/delete
- Responsive table design

🎨 **Premium UI/UX**
- Gradient backgrounds (purple/blue theme)
- Smooth animations and transitions
- Responsive design for mobile, tablet, desktop
- Proper spacing and visual hierarchy
- Emoji icons for better user engagement

## Tech Stack

- **Backend**: Django 5.1.6
- **Database**: SQLite3
- **Frontend**: HTML5, CSS3, JavaScript
- **Python**: 3.11

## Project Structure

```
crudproject/
├── crudproject/           # Main project settings
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── users/                 # Users app
│   ├── models.py          # User model
│   ├── views.py           # View functions (register, list, edit, delete)
│   ├── urls.py            # URL routing
│   ├── templates/
│   │   ├── register.html  # Registration form
│   │   ├── list.html      # User listing & search
│   │   ├── edit.html      # User edit form
│   │   └── delete_confirm.html  # Delete confirmation
│   └── migrations/
├── db.sqlite3             # Database
└── manage.py
```

## Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/registration-using-django.git
cd registration-using-django
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install django==5.1.6
```

4. **Apply migrations**
```bash
python manage.py migrate
```

5. **Run development server**
```bash
python manage.py runserver
```

6. **Access the application**
Open your browser and go to `http://127.0.0.1:8000/users/`

## Usage

### Register a New User
- Navigate to the registration page
- Fill in Full Name (min 3 characters), Email, and Age (18-120)
- Click "Register" button
- Get instant validation feedback

### View All Users
- Click "View Users" button from registration page
- See all registered users in a styled table
- View user count in statistics box

### Search Users
- Use the search bar on the users page
- Search by full name or email address
- Results update in real-time

### Edit User
- Click the "✏️ Edit" button next to any user
- Modify user information
- Click "Update" to save changes

### Delete User
- Click the "🗑️ Delete" button next to any user
- Confirm deletion on warning page
- User is permanently removed

## Key Features Explained

### Form Validation
- Client-side validation with toast notifications
- Real-time feedback on blur events
- Color-coded input states (valid/invalid)

### Animations
- Staggered fade-in animations on page load
- Smooth button hover effects
- Input focus animations
- Toast notification slide-in/out

### Responsive Design
- Mobile-first approach
- Breakpoint at 480px for smaller devices
- Touch-friendly button sizes
- Flexible layout

## Database Schema

**User Model**
```
- name: CharField (max 100 characters)
- email: EmailField (unique)
- age: IntegerField (18-120)
- created_at: Auto timestamp
```

## API Routes

| Method | URL | Description |
|--------|-----|-------------|
| GET, POST | `/users/` | Register new user |
| GET | `/users/list/` | View all users with search |
| GET, POST | `/users/edit/<id>/` | Edit user by ID |
| GET, POST | `/users/delete/<id>/` | Delete user by ID |

## Browser Support

- Chrome/Edge (latest)
- Firefox (latest)
- Safari (latest)
- Mobile browsers

## Future Enhancements

- [ ] User authentication & login
- [ ] Column sorting by headers
- [ ] Pagination for large datasets
- [ ] Data export to CSV/Excel
- [ ] User profile pages
- [ ] Email verification
- [ ] Dark mode toggle
- [ ] Advanced filters (by age range, date)

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is open source and available under the MIT License.

## Author

Created as a learning project for Django fundamentals.

## Support

For issues and questions, please create an issue in the repository.

---

**Made with ❤️ using Django**
