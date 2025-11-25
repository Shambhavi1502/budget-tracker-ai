import re
from collections import defaultdict
from datetime import datetime, timedelta
import statistics

class AIEngine:
    """AI Engine for categorization, insights, recommendations, and budget predictions"""
    
    def __init__(self):
        # Define categories and keywords with priority and better accuracy
        self.categories = {
            'Food & Dining': {
                'primary': ['restaurant', 'cafe', 'pizza', 'burger', 'coffee', 'breakfast', 'lunch', 'dinner', 'food delivery', 'doordash', 'uber eats', 'grubhub', 'chipotle', 'mcdonald', 'subway', 'starbucks'],
                'secondary': ['grocery', 'groceries', 'supermarket', 'market', 'whole foods', 'trader joe', 'costco', 'walmart', 'target', 'produce', 'meat', 'bakery', 'butcher', 'deli', 'fresh', 'food store', 'safeway', 'kroger', 'publix', 'instacart', 'food']
            },
            'Transportation': {
                'primary': ['uber', 'lyft', 'taxi', 'gas station', 'shell', 'chevron', 'exxon', 'bp gas', 'parking', 'metro', 'transit', 'bus', 'train', 'subway ticket', 'carpool', 'ride share'],
                'secondary': ['fuel', 'car wash', 'oil change', 'mechanic', 'automotive', 'tires', 'gas', 'transportation', 'vehicle', 'car maintenance']
            },
            'Entertainment': {
                'primary': ['movie', 'cinema', 'theater', 'spotify', 'netflix', 'hulu', 'disney', 'hbo', 'gaming', 'playstation', 'xbox', 'steam', 'twitch', 'concert', 'tickets', 'theatre', 'amc'],
                'secondary': ['game', 'fun', 'entertainment', 'sports', 'subscription', 'music', 'show', 'event']
            },
            'Shopping': {
                'primary': ['amazon', 'mall', 'store', 'shop', 'ebay', 'clothing', 'apparel', 'fashion', 'nike', 'adidas', 'zara', 'h&m', 'forever 21', 'gap', 'retail', 'department store'],
                'secondary': ['purchase', 'buy', 'clothes', 'shoes', 'boots', 'jacket', 'pants', 'shirt', 'dress', 'shopping', 'merchandise', 'retail store']
            },
            'Utilities': {
                'primary': ['electric', 'water', 'internet', 'phone bill', 'utility', 'power company', 'gas bill', 'wifi', 'verizon', 'at&t', 'comcast', 'spectrum', 'electric bill', 'water bill'],
                'secondary': ['bill payment', 'monthly bill', 'service', 'utilities', 'phone service', 'internet service']
            },
            'Health & Fitness': {
                'primary': ['gym', 'yoga', 'fitness', 'doctor', 'hospital', 'clinic', 'pharmacy', 'medicine', 'doctor visit', 'dental', 'dentist', 'cvs pharmacy', 'walgreens', 'pills', 'prescription'],
                'secondary': ['health', 'workout', 'exercise', 'health insurance', 'medical', 'health care', 'wellness', 'vitamin']
            },
            'Education': {
                'primary': ['school', 'university', 'college', 'course', 'tuition', 'udemy', 'coursera', 'education', 'learning platform', 'textbook', 'class'],
                'secondary': ['book', 'educational', 'training', 'study', 'online course', 'tutorial']
            },
            'Travel': {
                'primary': ['hotel', 'flight', 'airbnb', 'hostel', 'booking', 'travel', 'vacation', 'resort', 'airlines', 'delta', 'united', 'southwest', 'expedia', 'airfare'],
                'secondary': ['motel', 'lodge', 'airline', 'trip', 'tour', 'lodging']
            },
            'Other': {
                'primary': [],
                'secondary': []
            }
        }
        
        # Recommended budget percentages (% of income)
        self.budget_guidelines = {
            'Food & Dining': 0.12,
            'Transportation': 0.15,
            'Entertainment': 0.08,
            'Shopping': 0.10,
            'Utilities': 0.10,
            'Health & Fitness': 0.05,
            'Education': 0.05,
            'Travel': 0.08,
            'Other': 0.07
        }
    
    def categorize(self, description):
        """Categorize a transaction based on description using enhanced matching"""
        if not description:
            return 'Other'
        
        description_lower = description.lower().strip()
        best_match = 'Other'
        longest_match = 0
        
        # Check all categories
        for category, keywords_dict in self.categories.items():
            if category == 'Other':
                continue
            
            # Check primary keywords first (highest priority)
            for keyword in keywords_dict.get('primary', []):
                if keyword in description_lower and len(keyword) > longest_match:
                    best_match = category
                    longest_match = len(keyword)
            
            # Check secondary keywords (only if no primary match yet)
            if longest_match == 0:
                for keyword in keywords_dict.get('secondary', []):
                    if keyword in description_lower and len(keyword) > longest_match:
                        best_match = category
                        longest_match = len(keyword)
        
        return best_match
    
    def generate_insights(self, transactions):
        """Generate spending insights from transactions"""
        if not transactions:
            return {
                'totalSpent': 0,
                'averageTransaction': 0,
                'topCategory': 'N/A',
                'weeklyTrend': 'No data'
            }
        
        # Parse transactions
        expenses = [t for t in transactions if t.get('type') == 'expense']
        
        if not expenses:
            return {
                'totalSpent': 0,
                'averageTransaction': 0,
                'topCategory': 'N/A',
                'weeklyTrend': 'No expenses yet'
            }
        
        total_spent = sum(float(t['amount']) for t in expenses)
        average_transaction = total_spent / len(expenses)
        
        # Find top category
        category_totals = defaultdict(float)
        for t in expenses:
            category_totals[t['category']] += float(t['amount'])
        
        top_category = max(category_totals, key=category_totals.get) if category_totals else 'N/A'
        
        # Weekly trend
        today = datetime.now()
        week_ago = today - timedelta(days=7)
        week_expenses = [t for t in expenses if datetime.fromisoformat(t['date']) > week_ago]
        weekly_total = sum(float(t['amount']) for t in week_expenses)
        
        week_trend = "Spending is increasing" if weekly_total > (total_spent / 4) else "Spending is decreasing"
        
        return {
            'totalSpent': round(total_spent, 2),
            'averageTransaction': round(average_transaction, 2),
            'topCategory': top_category,
            'topCategoryAmount': round(category_totals.get(top_category, 0), 2),
            'weeklySpending': round(weekly_total, 2),
            'weeklyTrend': week_trend
        }
    
    def get_recommendations(self, transactions):
        """Generate spending recommendations"""
        if not transactions:
            return []
        
        expenses = [t for t in transactions if t.get('type') == 'expense']
        
        if not expenses:
            return ["Start tracking your expenses to get personalized recommendations"]
        
        # Calculate category spending
        category_totals = defaultdict(float)
        for t in expenses:
            category_totals[t['category']] += float(t['amount'])
        
        recommendations = []
        
        # Check for overspending in categories
        total_spent = sum(category_totals.values())
        budget_threshold = 0.3  # 30% of total for any single category
        
        for category, amount in category_totals.items():
            if amount > total_spent * budget_threshold:
                recommendations.append(f"You're spending {round(amount, 2)} on {category}. Consider setting a budget limit!")
        
        # Check food spending
        food_spending = category_totals.get('Food & Dining', 0)
        if food_spending > total_spent * 0.25:
            recommendations.append("Your food spending is high. Try meal prepping to save money!")
        
        # Check entertainment
        entertainment_spending = category_totals.get('Entertainment', 0)
        if entertainment_spending > total_spent * 0.15:
            recommendations.append("Entertainment expenses are noticeable. Consider reducing subscription services!")
        
        # Check transportation
        transport_spending = category_totals.get('Transportation', 0)
        if transport_spending > total_spent * 0.20:
            recommendations.append("Transportation costs are high. Consider carpooling or using public transit!")
        
        if not recommendations:
            recommendations.append("Your spending looks balanced! Keep up the good financial habits.")
        
        return recommendations
    
    def get_categories(self):
        """Return all available categories"""
        return list(self.categories.keys())
    
    def predict_budget(self, transactions):
        """Predict future budget based on spending patterns"""
        if not transactions:
            return {
                'prediction': 'Insufficient data',
                'confidence': 0,
                'estimatedMonthly': 0,
                'trend': 'No data'
            }
        
        expenses = [t for t in transactions if t.get('type') == 'expense']
        
        if len(expenses) < 3:
            return {
                'prediction': 'Need more data for accurate predictions',
                'confidence': 0.3,
                'estimatedMonthly': 0,
                'trend': 'Collecting data'
            }
        
        # Calculate weekly spending
        today = datetime.now()
        weeks_data = []
        
        for week_num in range(4):
            week_start = today - timedelta(days=7 * (week_num + 1))
            week_end = today - timedelta(days=7 * week_num)
            
            week_total = sum(
                float(t['amount']) for t in expenses
                if week_start < datetime.fromisoformat(t['date']) <= week_end
            )
            weeks_data.append(week_total)
        
        # Calculate average and trend
        average_weekly = sum(weeks_data) / len(weeks_data) if weeks_data else 0
        estimated_monthly = average_weekly * 4.3  # Average weeks in a month
        
        # Calculate trend
        if len(weeks_data) >= 2:
            trend_direction = weeks_data[0] - weeks_data[-1]
            if trend_direction > average_weekly * 0.1:
                trend = "📈 Spending Increasing"
            elif trend_direction < -average_weekly * 0.1:
                trend = "📉 Spending Decreasing"
            else:
                trend = "➡️ Spending Stable"
        else:
            trend = "Insufficient data"
        
        # Confidence based on data consistency
        variance = statistics.variance(weeks_data) if len(weeks_data) > 1 else 0
        cv = (variance ** 0.5) / average_weekly if average_weekly > 0 else 0
        confidence = max(0.4, 1 - min(cv, 1))
        
        return {
            'prediction': f'Based on your patterns, you\'ll likely spend ~${estimated_monthly:.2f} next month',
            'confidence': round(confidence, 2),
            'estimatedMonthly': round(estimated_monthly, 2),
            'trend': trend,
            'averageWeekly': round(average_weekly, 2)
        }
    
    def get_budget_enhancements(self, transactions):
        """Suggest budget enhancements to save money"""
        if not transactions:
            return {
                'enhancements': [],
                'potentialSavings': 0,
                'savingsPercentage': 0
            }
        
        expenses = [t for t in transactions if t.get('type') == 'expense']
        income = [t for t in transactions if t.get('type') == 'income']
        
        if not expenses or not income:
            return {
                'enhancements': ['Start tracking both income and expenses for better recommendations'],
                'potentialSavings': 0,
                'savingsPercentage': 0
            }
        
        total_income = sum(float(t['amount']) for t in income)
        total_expenses = sum(float(t['amount']) for t in expenses)
        
        # Calculate category spending percentages
        category_totals = defaultdict(float)
        for t in expenses:
            category_totals[t['category']] += float(t['amount'])
        
        enhancements = []
        potential_savings = 0
        
        # Compare against guidelines
        for category, percentage in self.budget_guidelines.items():
            actual_amount = category_totals.get(category, 0)
            budget_amount = total_income * percentage
            
            if actual_amount > budget_amount * 1.3:  # 30% over budget
                overspend = actual_amount - budget_amount
                potential_savings += overspend
                
                if category == 'Food & Dining':
                    enhancements.append({
                        'category': category,
                        'current': round(actual_amount, 2),
                        'recommended': round(budget_amount, 2),
                        'savings': round(overspend, 2),
                        'action': 'Meal prep 2-3 days a week, reduce restaurant visits'
                    })
                elif category == 'Entertainment':
                    enhancements.append({
                        'category': category,
                        'current': round(actual_amount, 2),
                        'recommended': round(budget_amount, 2),
                        'savings': round(overspend, 2),
                        'action': 'Cancel unused subscriptions, limit paid entertainment'
                    })
                elif category == 'Transportation':
                    enhancements.append({
                        'category': category,
                        'current': round(actual_amount, 2),
                        'recommended': round(budget_amount, 2),
                        'savings': round(overspend, 2),
                        'action': 'Use public transit, carpool, or bike when possible'
                    })
                elif category == 'Shopping':
                    enhancements.append({
                        'category': category,
                        'current': round(actual_amount, 2),
                        'recommended': round(budget_amount, 2),
                        'savings': round(overspend, 2),
                        'action': 'Set a weekly budget, avoid impulse purchases'
                    })
                else:
                    enhancements.append({
                        'category': category,
                        'current': round(actual_amount, 2),
                        'recommended': round(budget_amount, 2),
                        'savings': round(overspend, 2),
                        'action': f'Reduce spending in {category} category'
                    })
        
        savings_percentage = (potential_savings / total_expenses * 100) if total_expenses > 0 else 0
        
        return {
            'enhancements': enhancements,
            'potentialSavings': round(potential_savings, 2),
            'savingsPercentage': round(savings_percentage, 2),
            'totalIncome': round(total_income, 2),
            'totalExpenses': round(total_expenses, 2),
            'currentSavingsRate': round((total_income - total_expenses) / total_income * 100, 2) if total_income > 0 else 0
        }
    
    def get_advanced_recommendations(self, transactions):
        """Generate advanced AI-powered recommendations"""
        if not transactions:
            return []
        
        expenses = [t for t in transactions if t.get('type') == 'expense']
        income = [t for t in transactions if t.get('type') == 'income']
        
        if not expenses or not income:
            return []
        
        recommendations = []
        total_income = sum(float(t['amount']) for t in income)
        total_expenses = sum(float(t['amount']) for t in expenses)
        
        # Calculate category spending
        category_totals = defaultdict(float)
        transaction_count = defaultdict(int)
        for t in expenses:
            category_totals[t['category']] += float(t['amount'])
            transaction_count[t['category']] += 1
        
        # Recommendation 1: Savings Rate Analysis
        savings_rate = (total_income - total_expenses) / total_income if total_income > 0 else 0
        if savings_rate < 0.1:
            recommendations.append("⚠️ ALERT: Your savings rate is critically low (< 10%). Consider increasing income or cutting discretionary spending.")
        elif savings_rate >= 0.3:
            recommendations.append("🎉 EXCELLENT: Your savings rate is above 30%! You're on track for financial independence.")
        elif savings_rate >= 0.2:
            recommendations.append(f"👍 GOOD: Your savings rate is {savings_rate*100:.1f}%. Keep pushing towards 30%.")
        else:
            recommendations.append(f"⚡ FAIR: Your savings rate is {savings_rate*100:.1f}%. Target at least 20% for better financial health.")
        
        # Recommendation 2: Emergency Fund Goal
        monthly_expenses = total_expenses
        emergency_fund_needed = monthly_expenses * 6
        recommendations.append(f"💰 EMERGENCY FUND: Build ${emergency_fund_needed:.2f} (6 months of living expenses) for financial security.")
        
        # Recommendation 3: 50/30/20 Rule Analysis
        needs_percent = 0.5
        wants_percent = 0.3
        savings_percent = 0.2
        
        actual_needs = category_totals.get('Utilities', 0) + category_totals.get('Food & Dining', 0)
        actual_wants = category_totals.get('Entertainment', 0) + category_totals.get('Shopping', 0)
        
        recommendations.append(f"📊 50/30/20 BUDGET RULE: Allocate {int(needs_percent*100)}% to necessities, {int(wants_percent*100)}% to wants, {int(savings_percent*100)}% to savings.")
        
        # Recommendation 4: Top Spending Category Analysis
        max_category = max(category_totals, key=category_totals.get) if category_totals else None
        if max_category:
            max_spending = category_totals[max_category]
            avg_transaction = max_spending / transaction_count.get(max_category, 1)
            if max_spending > total_expenses * 0.35:
                recommendations.append(f"🎯 TOP EXPENSE: {max_category} (${max_spending:.2f}). Save 10% = ${max_spending * 0.1:.2f}/month!")
                recommendations.append(f"📋 Average {max_category} transaction: ${avg_transaction:.2f}. Monitor for optimization.")
        
        # Recommendation 5: Multi-transaction Detection
        for category, count in transaction_count.items():
            if count >= 10 and category in ['Food & Dining', 'Entertainment', 'Shopping']:
                avg = category_totals[category] / count
                recommendations.append(f"⚠️ FREQUENT SPENDING: {count} {category} transactions. Consolidate to save time and money!")
        
        # Recommendation 6: Income to Expense Ratio
        if total_income > 0:
            expense_ratio = total_expenses / total_income
            if expense_ratio > 0.9:
                recommendations.append(f"🚨 CRITICAL: You're spending {expense_ratio*100:.1f}% of income. Start cutting non-essentials now!")
            recommendations.append(f"📈 INCOME BOOST: Extra ${total_income * 0.15:.2f}/month income = 15% savings rate increase.")
        
        # Recommendation 7: Category-Specific Tips
        food_spending = category_totals.get('Food & Dining', 0)
        if food_spending > total_expenses * 0.25:
            recommendations.append(f"🍽️ FOOD OPTIMIZATION: Currently spending ${food_spending:.2f}. Meal prep 3x/week to save 20-30%.")
        
        transport_spending = category_totals.get('Transportation', 0)
        if transport_spending > total_expenses * 0.15:
            recommendations.append(f"🚗 TRANSPORT SAVINGS: Currently spending ${transport_spending:.2f}. Use transit/carpool to reduce by 30%.")
        
        entertainment_spending = category_totals.get('Entertainment', 0)
        if entertainment_spending > total_expenses * 0.10:
            recommendations.append(f"🎮 ENTERTAINMENT: Spending ${entertainment_spending:.2f}. Cancel unused subscriptions to save $10-50/month.")
        
        # Recommendation 8: Financial Goals
        recommendations.append(f"🎯 GROWTH: At current savings rate, you'll save ${(total_income - total_expenses) * 12:.2f} this year!")
        
        return recommendations
    
    def get_spending_score(self, transactions):
        """Calculate a financial health score (0-100)"""
        if not transactions:
            return 50
        
        expenses = [t for t in transactions if t.get('type') == 'expense']
        income = [t for t in transactions if t.get('type') == 'income']
        
        score = 50  # Base score
        
        if not income or not expenses:
            return score
        
        total_income = sum(float(t['amount']) for t in income)
        total_expenses = sum(float(t['amount']) for t in expenses)
        
        # Savings rate score
        savings_rate = (total_income - total_expenses) / total_income if total_income > 0 else 0
        if savings_rate >= 0.3:
            score += 25
        elif savings_rate >= 0.2:
            score += 15
        elif savings_rate >= 0.1:
            score += 5
        else:
            score -= 10
        
        # Expense diversity score
        category_totals = defaultdict(float)
        for t in expenses:
            category_totals[t['category']] += float(t['amount'])
        
        max_category_percent = max(category_totals.values()) / total_expenses if category_totals else 0
        if max_category_percent < 0.35:
            score += 15
        elif max_category_percent < 0.5:
            score += 5
        else:
            score -= 5
        
        # Transaction frequency
        if len(expenses) >= 10:
            score += 10
        
        return min(100, max(0, score))
    
    def detect_spending_patterns(self, transactions):
        """Detect recurring spending patterns"""
        if not transactions:
            return {'patterns': []}
        
        expenses = [t for t in transactions if t.get('type') == 'expense']
        
        if len(expenses) < 3:
            return {'patterns': []}
        
        patterns = []
        
        # Count transactions by description (similar purchases)
        description_totals = defaultdict(int)
        description_amounts = defaultdict(float)
        
        for t in expenses:
            desc_lower = t.get('description', '').lower()
            description_totals[desc_lower] += 1
            description_amounts[desc_lower] += float(t['amount'])
        
        # Find recurring patterns
        for desc, count in description_totals.items():
            if count >= 2:
                avg_amount = description_amounts[desc] / count
                total = description_amounts[desc]
                patterns.append({
                    'description': desc,
                    'frequency': count,
                    'average': round(avg_amount, 2),
                    'total': round(total, 2),
                    'monthlyProjection': round(avg_amount * 4.3, 2)
                })
        
        # Sort by frequency
        patterns.sort(key=lambda x: x['frequency'], reverse=True)
        
        return {'patterns': patterns[:5]}  # Return top 5
    
    def get_cost_comparison(self, transactions):
        """Compare your spending to standard guidelines"""
        if not transactions:
            return {}
        
        expenses = [t for t in transactions if t.get('type') == 'expense']
        income = [t for t in transactions if t.get('type') == 'income']
        
        if not expenses or not income:
            return {}
        
        total_income = sum(float(t['amount']) for t in income)
        total_expenses = sum(float(t['amount']) for t in expenses)
        
        category_totals = defaultdict(float)
        for t in expenses:
            category_totals[t['category']] += float(t['amount'])
        
        comparison = {}
        
        for category, guideline_percent in self.budget_guidelines.items():
            actual_amount = category_totals.get(category, 0)
            guideline_amount = total_income * guideline_percent
            actual_percent = (actual_amount / total_income * 100) if total_income > 0 else 0
            
            comparison[category] = {
                'actual': round(actual_amount, 2),
                'recommended': round(guideline_amount, 2),
                'actualPercent': round(actual_percent, 1),
                'recommendedPercent': round(guideline_percent * 100, 1),
                'status': 'Over' if actual_amount > guideline_amount * 1.2 else ('Under' if actual_amount < guideline_amount * 0.5 else 'OK')
            }
        
        return comparison
