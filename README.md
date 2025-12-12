# Library Management System

A modern, full-stack library management system with React frontend, FastAPI backend, and PostgreSQL database. Features a stunning UI inspired by QuestTime.net with animations, responsive design, and comprehensive book management.

## 🚀 Features

- **Modern UI/UX**: Dark theme with vibrant accents, smooth animations, and responsive design
- **User Authentication**: JWT-based authentication with role-based access control (User/Admin)
- **Book Management**: Browse, search, filter, and reserve books
- **Reservations**: Easy online reservation system
- **Responsive Design**: Optimized for desktop, tablet, and mobile devices
- **Real-time Updates**: Dynamic content loading and state management

## 🛠️ Technology Stack

### Frontend
- **React 18** with TypeScript
- **Vite** for fast development and building
- **Tailwind CSS** for styling
- **Framer Motion** for animations
- **Swiper.js** for carousels/sliders
- **React Router** for navigation
- **Axios** for API calls

### Backend
- **FastAPI** (Python)
- **SQLAlchemy** ORM
- **PostgreSQL** database
- **JWT** authentication
- **Pydantic** for data validation
- **Bcrypt** for password hashing

### DevOps
- **Docker** & **Docker Compose**
- **pgAdmin** for database management

## 📦 Installation & Setup

### Prerequisites
- Docker and Docker Compose installed
- OR Node.js 18+ and Python 3.11+

### Option 1: Using Docker (Recommended)

1. Clone the repository:
```bash
git clone <repository-url>
cd srs2
```

2. Start all services:
```bash
docker-compose up -d
```

3. Wait for services to initialize (about 30 seconds)

4. Access the applications:
   - **Frontend**: http://localhost:5173
   - **Backend API**: http://localhost:8000
   - **API Docs**: http://localhost:8000/docs
   - **pgAdmin**: http://localhost:5050

5. Database is automatically seeded with sample data

### Option 2: Manual Setup

#### Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python -m app.seed_data
uvicorn app.main:app --reload
```

#### Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

## 📱 Default Credentials

### Admin Account
- **Email**: admin@library.com
- **Password**: admin123

### User Account
- **Email**: user@library.com
- **Password**: user123

## 🎯 API Endpoints

### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login and get JWT token

### Books
- `GET /books` - Get all books (with filters)
- `GET /books/{id}` - Get book by ID
- `POST /books` - Create book (admin only)
- `PUT /books/{id}` - Update book (admin only)
- `DELETE /books/{id}` - Delete book (admin only)

### Reservations
- `GET /reservations` - Get user's reservations
- `POST /reservations` - Create reservation
- `DELETE /reservations/{id}` - Cancel reservation

### Users
- `GET /users/me` - Get current user info
- `GET /users` - Get all users (admin only)
- `PUT /users/{id}` - Update user
- `DELETE /users/{id}` - Delete user (admin only)

Full API documentation available at http://localhost:8000/docs

## 🗄️ Database Schema

- **users** - User accounts with roles
- **books** - Book catalog
- **book_copies** - Physical copies of books
- **issues** - Book lending records
- **reservations** - Book reservations
- **fines** - Outstanding fines

## 🎨 UI Features

- ✨ Hero section with auto-playing slider
- 📚 Card-based book layout with hover effects
- 🔍 Advanced search and filtering
- 📱 Fully responsive mobile menu
- 🌙 Dark theme with custom color palette
- ⚡ Smooth page transitions
- 🎭 Modal dialogs for user interactions

## 🔧 Development

### Backend Development
```bash
cd backend
# Run with auto-reload
uvicorn app.main:app --reload

# Run database migrations
alembic upgrade head
```

### Frontend Development
```bash
cd frontend
# Start dev server
npm run dev

# Build for production
npm run build
```

## 📝 Environment Variables

### Backend (.env)
```
DATABASE_URL=postgresql+psycopg2://library_user:library_pass@localhost:5432/library_db
SECRET_KEY=your-secret-key-here
```

### Frontend (.env)
```
VITE_API_URL=http://localhost:8000
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License.

## 🙏 Acknowledgments

- Inspired by QuestTime.net design
- Built with modern web technologies
- Focused on user experience and performance

## 📞 Support

For issues and questions, please open an issue on GitHub.

---

**Made with ❤️ using React, FastAPI, and PostgreSQL**
