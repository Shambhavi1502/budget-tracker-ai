# 💰 Budget Tracker AI

An intelligent, full-stack web application for personal financial management with AI-powered categorization, spending analysis, and personalized recommendations.

![Status](https://img.shields.io/badge/status-active-success)
![Python](https://img.shields.io/badge/python-3.8+-blue)
![Flask](https://img.shields.io/badge/flask-2.3.3-green)
![License](https://img.shields.io/badge/license-MIT-blue)

## 🎯 Features

- **🔐 User Authentication** - Secure login and signup system
- **💳 Transaction Management** - Add, view, and manage income and expenses
- **🤖 AI Categorization** - Automatic expense categorization using machine learning
- **📊 Visual Analytics** - Interactive charts and spending visualization
- **🔮 Budget Predictions** - AI-powered budget forecasting
- **💡 Smart Recommendations** - Personalized spending improvement suggestions
- **❤️ Financial Health Score** - Get a 0-100 health rating for your finances
- **🔄 Pattern Detection** - Identify recurring spending patterns
- **📈 Budget Comparison** - Compare actual spending vs. budget guidelines
- **📱 Responsive Design** - Works perfectly on desktop, tablet, and mobile

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher

### Installation & Running

**Step 1:** Install dependencies
```bash
pip install -r requirements.txt
```

**Step 2:** Start backend (Terminal 1)
```bash
python app.py
```
Backend runs on: `http://localhost:5000`

**Step 3:** Start frontend (Terminal 2)
```bash
cd frontend
python -m http.server 8000
```
Frontend runs on: `http://localhost:8000`

**Step 4:** Access the app
- **Login**: http://localhost:8000/login.html
- **Demo**: Username: `demo` | Password: `demo123`
- **Dashboard**: http://localhost:8000/dashboard.html
- **Add Transactions**: http://localhost:8000/index.html

## 📁 Project Structure

```
budget-tracker-ai/
├── app.py                    # Flask backend API
├── ai_engine.py              # AI and analytics engine
├── database.py               # Database configuration
├── requirements.txt          # Python dependencies
├── Procfile                  # Deployment config
├── DEPLOYMENT_GUIDE.md       # Deployment instructions
├── README.md                 # This file
└── frontend/
    ├── login.html            # Login/Signup page
    ├── dashboard.html        # Analytics dashboard
    ├── index.html            # Add transaction form
    ├── styles.css            # Main styling
    ├── login.css             # Login styling
    ├── scripts.js            # Frontend JavaScript
    └── login.js              # Authentication
```

## 🤖 AI Features

### Smart Categorization
Automatically categorizes expenses into:
- Food & Dining, Transportation, Entertainment, Shopping
- Utilities, Health & Fitness, Education, Travel, Other

### Personalized Recommendations
- Spending analysis
- Budget optimization tips
- Overspending alerts
- Financial habits insights

### Budget Predictions
- Weekly/monthly forecasts
- Spending trends
- Confidence scores

### Financial Health Score
0-100 score based on income-to-expense ratio and budget adherence

## 🔧 API Endpoints

### Base: `http://localhost:5000/api`

**Transactions:**
- `GET /transactions` - Get all transactions
- `POST /transactions` - Add new transaction

**Analytics:**
- `GET /insights` - Insights and recommendations
- `GET /dashboard` - Dashboard summary
- `GET /budget-prediction` - Forecast
- `GET /advanced-recommendations` - AI recommendations
- `GET /spending-score` - Financial health
- `GET /spending-patterns` - Recurring expenses
- `GET /cost-comparison` - Budget vs actual

## 🛠️ Technology Stack

- **Backend**: Flask, SQLAlchemy, SQLite
- **Frontend**: HTML5, CSS3, JavaScript, Chart.js
- **Database**: SQLite (local), PostgreSQL (production)
- **Language**: Python 3.8+

## 🚀 Deploy to Production

### Render (Recommended - Free)
1. Push to GitHub
2. Create account at render.com
3. Create Web Service
4. Connect GitHub repo
5. Set Python version to 3.11
6. Build: `pip install -r requirements.txt`
7. Start: `gunicorn app:app`

See [DEPLOYMENT_GUIDE.md](./DEPLOYMENT_GUIDE.md) for:
- Heroku deployment
- AWS setup
- Environment configuration
- Security checklist
- Performance optimization

## 🔐 Security

- Client-side session management
- Input validation
- CORS protection
- XSS prevention
- CSRF ready for production

## 📊 Database

- **Local**: SQLite (automatic setup)
- **Production**: PostgreSQL via environment variable

## 💻 Usage Examples

**Add Expense:**
1. Go to http://localhost:8000/index.html
2. Amount: 50, Description: "Groceries", Type: Expense
3. AI automatically categorizes as "Food & Dining"

**View Dashboard:**
- Charts showing spending by category
- Recommendations and insights
- Financial health score
- Budget predictions

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| Login not working | Clear cache, enable JavaScript |
| Dashboard not loading | Check backend running on 5000 |
| Transactions not saving | Verify `budget_tracker.db` exists |
| CORS errors | Check `API_BASE` URL in scripts.js |

## 📈 Performance

- SQLite for fast local access
- Chart.js canvas rendering
- Lazy loading support
- Session caching

## 📝 Future Features

- [ ] Bank API integration
- [ ] Email notifications
- [ ] Mobile app
- [ ] Advanced ML models
- [ ] Multi-user support
- [ ] CSV/PDF exports
- [ ] Dark mode
- [ ] Recurring bill management

## 🤝 Contributing

Contributions welcome! Fork, create feature branch, commit, push, and submit PR.

## 📄 License

MIT License - See LICENSE file for details

## 🎓 Resources

- Flask: https://flask.palletsprojects.com
- SQLAlchemy: https://sqlalchemy.org
- Chart.js: https://www.chartjs.org

---

**Made with ❤️ for better financial management** 💰

Ready to deploy? Check [DEPLOYMENT_GUIDE.md](./DEPLOYMENT_GUIDE.md)
