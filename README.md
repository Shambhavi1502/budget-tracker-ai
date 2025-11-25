# Budget Tracker AI 💰

A smart budget tracking application with AI-powered categorization, spending insights, and personalized recommendations.

## Features

- ✨ **Smart Categorization**: AI automatically categorizes transactions
- 📊 **Visual Analytics**: Charts and dashboards for spending analysis
- 💡 **Smart Recommendations**: Personalized spending advice based on patterns
- 📱 **Responsive Design**: Works on desktop and mobile
- 🚀 **Easy to Use**: Simple and intuitive interface

## Project Structure

```
budget-tracker-ai/
├── app.py              # Flask backend server
├── ai_engine.py        # AI logic (categorization, insights, recommendations)
├── requirements.txt    # Python dependencies
├── README.md          # This file
│
├── data/
│   └── transactions.csv  # Transaction data storage
│
└── frontend/
    ├── index.html       # Add transactions page
    ├── dashboard.html   # Analytics dashboard
    ├── styles.css       # CSS styling
    └── scripts.js       # Frontend JavaScript (API calls, charts)
```

## Installation

### Backend Setup

1. Install Python 3.8+

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the Flask server:
```bash
python app.py
```

The API will be available at `http://localhost:5000`

### Frontend Setup

Simply open `frontend/index.html` in your browser or serve it with a simple HTTP server:

```bash
# Using Python 3
python -m http.server 8000

# Then visit http://localhost:8000/frontend/index.html
```

## API Endpoints

### Transactions
- `GET /api/transactions` - Get all transactions
- `POST /api/transactions` - Add a new transaction

### Insights
- `GET /api/insights` - Get spending insights and recommendations
- `GET /api/dashboard` - Get dashboard data (summary + charts)

### Categories
- `GET /api/categories` - Get available categories

## Supported Categories

- Food & Dining
- Transportation
- Entertainment
- Shopping
- Utilities
- Health & Fitness
- Education
- Travel
- Other

## Usage

### Adding Transactions

1. Go to "Add Transaction" page
2. Enter the amount and description
3. Select transaction type (Expense/Income)
4. Click "Add Transaction"
5. The AI will automatically categorize it

### View Dashboard

1. Click on "Dashboard"
2. View your:
   - Total income and expenses
   - Spending by category (pie chart)
   - Income vs Expenses (bar chart)
   - Spending insights
   - Personalized recommendations

## Technologies Used

### Backend
- Python Flask - Web framework
- Flask-CORS - Cross-origin support
- CSV - Data storage

### Frontend
- HTML5 - Structure
- CSS3 - Styling
- Chart.js - Data visualization
- Vanilla JavaScript - Interactivity

## Future Enhancements

- Database integration (SQLite/PostgreSQL)
- User authentication
- Monthly budget limits
- Advanced ML models
- Mobile app
- Data export (PDF/Excel)
- Recurring transactions
- Multiple user accounts

## License

This project is open source and available under the MIT License.

## Contributing

Feel free to fork this project and submit pull requests for any improvements.

## Support

For issues or questions, please open an issue on the repository.

---

Made with ❤️ for better financial management
