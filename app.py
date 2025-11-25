from flask import Flask, request, jsonify
from flask_cors import CORS
import json
from ai_engine import AIEngine
from database import SessionLocal, Transaction, init_db
from datetime import datetime
import os

app = Flask(__name__, static_folder='frontend', static_url_path='')
CORS(app)

# Production settings
if os.environ.get('FLASK_ENV') != 'development':
    app.config['DEBUG'] = False

# Initialize database
init_db()

# Initialize AI Engine
ai_engine = AIEngine()

def get_transactions_from_db():
    """Helper function to get all transactions from database"""
    db = SessionLocal()
    transactions = db.query(Transaction).all()
    db.close()
    
    transactions_list = []
    for t in transactions:
        transactions_list.append({
            'id': t.id,
            'amount': str(t.amount),
            'description': t.description,
            'category': t.category,
            'date': t.date.isoformat(),
            'type': t.type
        })
    return transactions_list

# ===================== Health Check =====================

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint for deployment"""
    return jsonify({
        'status': 'healthy',
        'service': 'Budget Tracker AI Backend',
        'version': '1.0.0'
    }), 200

@app.route('/', methods=['GET'])
def home():
    """Redirect to login page"""
    return jsonify({
        'message': 'Budget Tracker AI API',
        'version': '1.0.0',
        'endpoints': {
            'API Base': '/api',
            'Health': '/health',
            'Docs': '/docs'
        }
    }), 200

@app.route('/api/transactions', methods=['GET'])
def get_transactions():
    """Retrieve all transactions"""
    try:
        db = SessionLocal()
        transactions = db.query(Transaction).all()
        db.close()
        
        transactions_list = []
        for t in transactions:
            transactions_list.append({
                'id': t.id,
                'amount': t.amount,
                'description': t.description,
                'category': t.category,
                'date': t.date.isoformat(),
                'type': t.type
            })
        return jsonify(transactions_list)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/transactions', methods=['POST'])
def add_transaction():
    """Add a new transaction"""
    data = request.json
    try:
        # Categorize the transaction
        category = ai_engine.categorize(data.get('description', ''))
        
        # Get transaction ID
        transaction_id = str(int(datetime.now().timestamp() * 1000))
        
        # Create transaction object
        db = SessionLocal()
        transaction = Transaction(
            id=transaction_id,
            amount=float(data.get('amount')),
            description=data.get('description'),
            category=category,
            date=datetime.now(),
            type=data.get('type', 'expense')
        )
        
        # Save to database
        db.add(transaction)
        db.commit()
        db.refresh(transaction)
        db.close()
        
        return jsonify({
            'id': transaction.id,
            'amount': transaction.amount,
            'description': transaction.description,
            'category': transaction.category,
            'date': transaction.date.isoformat(),
            'type': transaction.type
        }), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/insights', methods=['GET'])
def get_insights():
    """Get spending insights and recommendations"""
    try:
        transactions = get_transactions_from_db()
        
        insights = ai_engine.generate_insights(transactions)
        recommendations = ai_engine.get_recommendations(transactions)
        
        return jsonify({
            'insights': insights,
            'recommendations': recommendations
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/categories', methods=['GET'])
def get_categories():
    """Get all categories"""
    return jsonify(ai_engine.get_categories())

@app.route('/api/dashboard', methods=['GET'])
def get_dashboard():
    """Get dashboard data (summary + charts)"""
    try:
        transactions = get_transactions_from_db()
        
        # Calculate summary stats
        total_expenses = sum(float(t['amount']) for t in transactions if t['type'] == 'expense')
        total_income = sum(float(t['amount']) for t in transactions if t['type'] == 'income')
        
        # Group by category
        category_totals = {}
        for t in transactions:
            cat = t['category']
            amount = float(t['amount'])
            category_totals[cat] = category_totals.get(cat, 0) + amount
        
        return jsonify({
            'totalExpenses': total_expenses,
            'totalIncome': total_income,
            'categoryTotals': category_totals,
            'transactionCount': len(transactions)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/budget-prediction', methods=['GET'])
def get_budget_prediction():
    """Get budget predictions based on spending patterns"""
    try:
        transactions = get_transactions_from_db()
        prediction = ai_engine.predict_budget(transactions)
        return jsonify(prediction)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/budget-enhancements', methods=['GET'])
def get_budget_enhancements():
    """Get budget enhancement recommendations"""
    try:
        transactions = get_transactions_from_db()
        enhancements = ai_engine.get_budget_enhancements(transactions)
        return jsonify(enhancements)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/advanced-recommendations', methods=['GET'])
def get_advanced_recommendations():
    """Get advanced AI-powered recommendations"""
    try:
        transactions = get_transactions_from_db()
        recommendations = ai_engine.get_advanced_recommendations(transactions)
        return jsonify({'recommendations': recommendations})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/spending-score', methods=['GET'])
def get_spending_score():
    """Get financial health score"""
    try:
        transactions = get_transactions_from_db()
        score = ai_engine.get_spending_score(transactions)
        return jsonify({'score': score})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/spending-patterns', methods=['GET'])
def get_spending_patterns():
    """Get recurring spending patterns"""
    try:
        transactions = get_transactions_from_db()
        patterns = ai_engine.detect_spending_patterns(transactions)
        return jsonify(patterns)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/cost-comparison', methods=['GET'])
def get_cost_comparison():
    """Get cost comparison vs guidelines"""
    try:
        transactions = get_transactions_from_db()
        comparison = ai_engine.get_cost_comparison(transactions)
        return jsonify(comparison)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=os.environ.get('FLASK_ENV') == 'development', port=port, host='0.0.0.0')
