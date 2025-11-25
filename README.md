# Reddit Clone Admin Panel

A comprehensive Django-based administration panel for managing Reddit-like content with OAuth authentication, CRUD operations, and admin moderation features.

## Features

### Authentication & Authorization
- **Simple Authentication**: Username/password login with JWT tokens
- **Social Authentication**: OAuth2 integration (Google, GitHub, etc.)
- **Admin Permissions**: Role-based access control for admin operations

### Core Functionality
- **Subreddits**: Create, read, update, delete subreddits
- **Posts**: Full CRUD operations for posts with voting
- **Comments**: Nested comments support with CRUD operations
- **Users**: Profile management, follow/unfollow functionality

### Admin Moderation
- **Hide/Unhide**: Control visibility of subreddits, posts, and comments
- **Block/Unblock**: Manage user access to the platform
- **Content Moderation**: Admin-only endpoints for content management

### Technical Features
- **RESTful API**: Django REST Framework with comprehensive endpoints
- **Database**: PostgreSQL with optimized queries
- **Testing**: Unit, integration, and functional tests with >80% coverage
- **Docker**: Containerized development and deployment
- **API Documentation**: Auto-generated with drf-spectacular

## Tech Stack

- **Framework**: Django 4.2+
- **API**: Django REST Framework 3.14+
- **Authentication**: Django OAuth Toolkit, Social Auth App Django
- **Database**: PostgreSQL 15+
- **Testing**: pytest, pytest-django, factory-boy
- **Code Quality**: black, flake8, isort, mypy
- **Containerization**: Docker, Docker Compose
- **Dependency Management**: Poetry

## Quick Start

### Prerequisites

- Python 3.11+
- Poetry
- PostgreSQL 15+ (or use Docker)
- Docker & Docker Compose (optional)

### Local Development Setup

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd reddit-clone-admin
   ```

2. **Install dependencies**:
   ```bash
   make install
   ```

3. **Set up environment variables**:
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

4. **Run migrations**:
   ```bash
   make migrate
   ```

5. **Create a superuser**:
   ```bash
   make superuser
   ```

6. **Start the development server**:
   ```bash
   make run
   ```

7. **Access the application**:
   - API: http://localhost:8000/api/
   - Admin Panel: http://localhost:8000/admin/
   - API Documentation: http://localhost:8000/api/schema/swagger-ui/

### Docker Development Setup

1. **Start services**:
   ```bash
   make docker-up
   ```

2. **Run migrations**:
   ```bash
   docker-compose exec web python manage.py migrate
   ```

3. **Create a superuser**:
   ```bash
   docker-compose exec web python manage.py createsuperuser
   ```

4. **Access the application**:
   - API: http://localhost:8000/api/
   - Admin Panel: http://localhost:8000/admin/

## Makefile Commands

| Command | Description |
|---------|-------------|
| `make install` | Install dependencies with Poetry |
| `make migrate` | Run database migrations |
| `make run` | Start development server |
| `make test` | Run all tests |
| `make test-unit` | Run unit tests only |
| `make test-integration` | Run integration tests only |
| `make test-functional` | Run functional tests only |
| `make coverage` | Generate coverage report |
| `make lint` | Run code quality checks |
| `make format` | Format code with black and isort |
| `make docker-build` | Build Docker image |
| `make docker-up` | Start Docker Compose services |
| `make docker-down` | Stop Docker Compose services |
| `make shell` | Open Django shell |
| `make superuser` | Create superuser |
| `make clean` | Clean temporary files |

## API Endpoints

### Authentication
- `POST /api/auth/register/` - Register new user
- `POST /api/auth/login/` - Login user
- `POST /api/auth/token/` - Get OAuth token
- `POST /api/auth/token/refresh/` - Refresh OAuth token
- `GET /api/auth/social/` - Social authentication endpoints

### Users
- `GET /api/users/` - List users
- `GET /api/users/{id}/` - Get user details
- `PUT /api/users/{id}/` - Update user profile
- `POST /api/users/{id}/follow/` - Follow user
- `POST /api/users/{id}/unfollow/` - Unfollow user
- `POST /api/users/{id}/block/` - Block user (admin only)
- `POST /api/users/{id}/unblock/` - Unblock user (admin only)

### Subreddits
- `GET /api/subreddits/` - List subreddits
- `POST /api/subreddits/` - Create subreddit
- `GET /api/subreddits/{id}/` - Get subreddit details
- `PUT /api/subreddits/{id}/` - Update subreddit
- `DELETE /api/subreddits/{id}/` - Delete subreddit
- `POST /api/subreddits/{id}/hide/` - Hide subreddit (admin only)
- `POST /api/subreddits/{id}/unhide/` - Unhide subreddit (admin only)

### Posts
- `GET /api/posts/` - List posts
- `POST /api/posts/` - Create post
- `GET /api/posts/{id}/` - Get post details
- `PUT /api/posts/{id}/` - Update post
- `DELETE /api/posts/{id}/` - Delete post
- `POST /api/posts/{id}/vote/` - Vote on post
- `POST /api/posts/{id}/hide/` - Hide post (admin only)
- `POST /api/posts/{id}/unhide/` - Unhide post (admin only)

### Comments
- `GET /api/comments/` - List comments
- `POST /api/comments/` - Create comment
- `GET /api/comments/{id}/` - Get comment details
- `PUT /api/comments/{id}/` - Update comment
- `DELETE /api/comments/{id}/` - Delete comment
- `POST /api/comments/{id}/vote/` - Vote on comment
- `POST /api/comments/{id}/hide/` - Hide comment (admin only)
- `POST /api/comments/{id}/unhide/` - Unhide comment (admin only)

## Testing

### Run All Tests
```bash
make test
```

### Run Specific Test Types
```bash
make test-unit          # Unit tests
make test-integration   # Integration tests
make test-functional    # Functional tests
```

### Generate Coverage Report
```bash
make coverage
```

Coverage reports are generated in `htmlcov/index.html`.

## Code Quality

### Format Code
```bash
make format
```

### Run Linters
```bash
make lint
```

## Project Structure

```
reddit-clone-admin/
├── apps/
│   ├── authentication/     # OAuth authentication
│   ├── users/             # User management
│   ├── subreddits/        # Subreddit CRUD
│   ├── posts/             # Post CRUD
│   └── comments/          # Comment CRUD
├── config/
│   ├── settings/          # Django settings
│   │   ├── base.py
│   │   ├── development.py
│   │   ├── production.py
│   │   └── test.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── tests/
│   ├── unit/              # Unit tests
│   ├── integration/       # Integration tests
│   └── functional/        # Functional tests
├── Dockerfile
├── docker-compose.yml
├── Makefile
├── pyproject.toml
└── README.md
```

## Environment Variables

Create a `.env` file with the following variables:

```env
# Django
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Database
DB_NAME=reddit_admin
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432

# OAuth
OAUTH_CLIENT_ID=your-client-id
OAUTH_CLIENT_SECRET=your-client-secret

# Social Auth (Google)
SOCIAL_AUTH_GOOGLE_OAUTH2_KEY=your-google-client-id
SOCIAL_AUTH_GOOGLE_OAUTH2_SECRET=your-google-client-secret
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests and linters
5. Submit a pull request

## License

MIT License
