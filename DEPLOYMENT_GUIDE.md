# Budget Tracker AI - Deployment Guide

## Project Overview
Budget Tracker AI is a full-stack web application for tracking finances with AI-powered categorization, spending analysis, and personalized recommendations.

### Features
✅ User Authentication (Login/Signup)
✅ Transaction Management (Add/View expenses and income)
✅ AI-Powered Categorization (Smart expense categorization)
✅ Spending Insights & Analytics (Visual dashboards and charts)
✅ Budget Predictions (AI forecasting)
✅ Personalized Recommendations (Smart spending tips)
✅ Financial Health Scoring (0-100 score system)
✅ Spending Patterns Detection (Recurring expenses)
✅ Responsive Design (Mobile-friendly)

---

## Local Development Setup

### Prerequisites
- Python 3.8 or higher
- Git
- A code editor (VS Code recommended)

### Installation Steps

1. **Clone/Navigate to Project**
```bash
cd budget-tracker-ai
```

2. **Create Virtual Environment**
```bash
python -m venv venv
source venv/Scripts/activate  # On Windows
# or
source venv/bin/activate  # On macOS/Linux
```

3. **Install Dependencies**
```bash
pip install -r requirements.txt
```

4. **Run the Application**

Terminal 1 - Start Backend:
```bash
cd budget-tracker-ai
python app.py
```
Backend will run on: `http://localhost:5000`

Terminal 2 - Start Frontend:
```bash
cd budget-tracker-ai/frontend
python -m http.server 8000
```
Frontend will run on: `http://localhost:8000`

5. **Access the Application**
- Login Page: http://localhost:8000/login.html
- Demo Credentials: 
  - Username: `demo`
  - Password: `demo123`

---

## Deployment Options

### Option 1: Heroku Deployment (FREE Tier)

#### Requirements
- Heroku Account (free at heroku.com)
- Heroku CLI installed

#### Steps

1. **Create Heroku App**
```bash
heroku login
heroku create your-app-name
```

2. **Add Procfile** (already included in project)
Contains: 
```
web: gunicorn app:app
```

3. **Update requirements.txt** with Gunicorn
```bash
pip install gunicorn
pip freeze > requirements.txt
```

4. **Deploy to Heroku**
```bash
git init
git add .
git commit -m "Initial commit"
git push heroku main
```

5. **Access Live App**
```
https://your-app-name.herokuapp.com/frontend/login.html
```

### Option 2: Render Deployment (Recommended - Free)

#### Steps

1. **Create Render Account** at render.com

2. **Connect GitHub Repository**
- Push your code to GitHub
- Connect GitHub to Render

3. **Create New Web Service**
- Select GitHub repository
- Build Command: `pip install -r requirements.txt`
- Start Command: `gunicorn app:app`
- Environment: Python 3.9

4. **Deploy**
- Render will automatically deploy
- Access at: `https://your-service.render.com`

### Option 3: Vercel + FastAPI (For Better Frontend Hosting)

#### Backend on Render/Heroku
#### Frontend on Vercel

1. **Frontend Deployment**
```bash
npm install -g vercel
vercel
```

2. **Update API_BASE in scripts.js**
```javascript
const API_BASE = 'https://your-api-url.herokuapp.com/api';
```

### Option 4: AWS Deployment

#### EC2 + RDS + S3

1. **EC2 Instance Setup**
- Launch Ubuntu EC2 instance
- SSH into instance
- Clone repository
- Install Python and dependencies
- Run application

2. **RDS Database**
- Use PostgreSQL on RDS
- Update database URL in code

3. **Static Files on S3**
- Upload frontend files to S3
- Configure CloudFront CDN

---

## Environment Configuration

### Create `.env` file
```
FLASK_ENV=production
FLASK_DEBUG=False
DATABASE_URL=sqlite:///budget_tracker.db
SECRET_KEY=your-secret-key-here
```

### Update app.py for production
```python
import os
from dotenv import load_dotenv

load_dotenv()

# Use environment variables
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key')
```

---

## Database Setup

### Local SQLite (Current Setup)
- Automatic setup on first run
- Database file: `budget_tracker.db`
- Perfect for development and small deployments

### Production PostgreSQL
```python
# Update database.py
import os
DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///budget_tracker.db')

engine = create_engine(DATABASE_URL)
```

---

## Frontend Optimization

### Before Deployment

1. **Minify CSS/JS**
```bash
npm install -g minify
minify frontend/scripts.js > frontend/scripts.min.js
```

2. **Update index references**
```html
<script src="scripts.min.js"></script>
```

3. **Enable GZIP Compression** (Handled by servers)

### CDN Integration
```html
<!-- Replace local Chart.js with CDN -->
<script src="https://cdn.jsdelivr.net/npm/chart.js@3.9.1/dist/chart.min.js"></script>
```

---

## Security Checklist

- [ ] Enable HTTPS (automatic on Heroku/Render)
- [ ] Set strong SECRET_KEY
- [ ] Use environment variables for secrets
- [ ] Enable CORS only for trusted domains
- [ ] Validate all user inputs
- [ ] Hash passwords (implement in production)
- [ ] Use CSRF tokens for forms
- [ ] Keep dependencies updated
- [ ] Set DEBUG=False in production
- [ ] Use secure session storage

### Update CORS for production
```python
# app.py
CORS(app, resources={
    r"/api/*": {
        "origins": ["https://yourdomain.com"],
        "methods": ["GET", "POST"],
        "allow_headers": ["Content-Type"]
    }
})
```

---

## Performance Optimization

### Backend
- Add caching: `pip install flask-caching`
- Use connection pooling
- Optimize database queries
- Implement API rate limiting

### Frontend
- Lazy load charts
- Implement pagination
- Use local storage caching
- Minimize API calls

### Code Example - Caching
```python
from flask_caching import Cache

cache = Cache(app, config={'CACHE_TYPE': 'simple'})

@app.route('/api/insights')
@cache.cached(timeout=300)
def get_insights():
    # Your code here
    pass
```

---

## Monitoring & Logging

### Backend Logging
```python
import logging

logging.basicConfig(filename='app.log', level=logging.INFO)
logger = logging.getLogger(__name__)

@app.route('/api/transactions', methods=['POST'])
def add_transaction():
    logger.info(f"Adding transaction: {data}")
    # Your code
```

### Production Services
- **Error Tracking**: Sentry (sentry.io)
- **Performance**: New Relic
- **Monitoring**: Datadog
- **Logs**: LogRocket

---

## Troubleshooting

### Database Connection Error
```
Solution: Ensure SQLite permissions or PostgreSQL is accessible
Check: DATABASE_URL environment variable
```

### CORS Error
```
Solution: Update CORS configuration
Check: frontend/scripts.js API_BASE URL
```

### Port Already in Use
```bash
# Find process on port 5000
netstat -ano | findstr :5000
# Kill process
taskkill /PID <PID> /F
```

### Login Not Working
```
Check browser console for JavaScript errors
Verify sessionStorage is enabled
Clear browser cache and cookies
```

---

## API Documentation

### Base URL
- Local: `http://localhost:5000/api`
- Production: `https://your-app.com/api`

### Endpoints

#### Transactions
- `GET /api/transactions` - Get all transactions
- `POST /api/transactions` - Add new transaction

#### Analytics
- `GET /api/insights` - Get spending insights
- `GET /api/dashboard` - Get dashboard data
- `GET /api/budget-prediction` - Get budget forecast
- `GET /api/advanced-recommendations` - Get AI recommendations
- `GET /api/spending-score` - Get financial health score
- `GET /api/spending-patterns` - Get recurring patterns
- `GET /api/cost-comparison` - Get budget vs actual

---

## Next Steps for Production

1. **User Database** - Store users securely with hashed passwords
2. **Email Verification** - Add email confirmation on signup
3. **Password Recovery** - Implement forgot password
4. **Two-Factor Authentication** - Add 2FA for security
5. **Export Features** - CSV/PDF reports
6. **Mobile App** - React Native or Flutter
7. **API Documentation** - Swagger/OpenAPI
8. **Testing** - Unit and integration tests
9. **CI/CD Pipeline** - GitHub Actions or GitLab CI
10. **Backup Strategy** - Automated database backups

---

## Support & Documentation

- Backend API: Flask documentation at flask.palletsprojects.com
- Frontend: Vanilla JavaScript (no framework needed)
- Database: SQLAlchemy at sqlalchemy.org
- Deployment: Render docs at render.com/docs

---

## License
This project is open source and available under the MIT License.

---

**Ready to Deploy!** 🚀

Choose your deployment platform above and follow the specific steps. Most deployments will take 5-10 minutes.

For questions or issues, check the troubleshooting section or refer to official documentation of your chosen platform.
