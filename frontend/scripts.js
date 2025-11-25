// API Base URL
const API_BASE = 'http://localhost:5000/api';

// ===================== Authentication =====================

function checkLoginStatus() {
    const user = sessionStorage.getItem('user');
    if (!user) {
        // Not logged in, redirect to login page
        window.location.href = 'login.html';
        return null;
    }
    
    try {
        return JSON.parse(user);
    } catch (e) {
        window.location.href = 'login.html';
        return null;
    }
}

function logout() {
    sessionStorage.removeItem('user');
    localStorage.removeItem('rememberedUsername');
    window.location.href = 'login.html';
}

function displayUserName() {
    const user = JSON.parse(sessionStorage.getItem('user') || '{}');
    const userName = document.getElementById('userName');
    if (userName && user.username) {
        userName.textContent = `👤 ${user.username}`;
    }
}

// ===================== Transaction Form =====================

document.addEventListener('DOMContentLoaded', () => {
    // Check login status for all pages
    checkLoginStatus();
    displayUserName();
    
    const form = document.getElementById('transactionForm');
    if (form) {
        form.addEventListener('submit', handleAddTransaction);
    }

    // Load transactions if on index page
    if (document.getElementById('transactionsList')) {
        loadTransactions();
    }

    // Load dashboard if on dashboard page
    if (document.getElementById('categoryChart')) {
        loadDashboard();
        initializeGreeting();
    }
});

async function handleAddTransaction(e) {
    e.preventDefault();

    const amount = document.getElementById('amount').value;
    const description = document.getElementById('description').value;
    const type = document.getElementById('type').value;

    if (!amount || !description) {
        showMessage('Please fill in all fields', 'error');
        return;
    }

    try {
        const response = await fetch(`${API_BASE}/transactions`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                amount: parseFloat(amount),
                description,
                type,
            }),
        });

        if (response.ok) {
            const data = await response.json();
            const messages = [
                `✅ Got it! I've logged your ${type === 'income' ? 'income' : 'expense'} of $${amount}.`,
                `🎯 Perfect! ${data.category} expense recorded!`,
                `💾 Saved! I'll use this to improve my recommendations.`,
                `✨ Thank you for tracking! Every transaction helps.`
            ];
            showMessage(messages[Math.floor(Math.random() * messages.length)], 'success');
            document.getElementById('transactionForm').reset();
            loadTransactions();
        } else {
            showMessage('❌ Something went wrong. Please try again.', 'error');
        }
    } catch (error) {
        showMessage(`❌ Error: ${error.message}`, 'error');
    }
}

// ===================== Load Transactions =====================

async function loadTransactions() {
    try {
        const response = await fetch(`${API_BASE}/transactions`);
        const transactions = await response.json();

        const listContainer = document.getElementById('transactionsList');

        if (transactions.length === 0) {
            listContainer.innerHTML = '<p>No transactions yet. Add one to get started!</p>';
            return;
        }

        listContainer.innerHTML = transactions
            .reverse()
            .map((t) => `
            <div class="transaction-item">
                <div class="transaction-info">
                    <div class="transaction-description">${t.description}</div>
                    <div class="transaction-meta">
                        <span class="transaction-category">${t.category}</span>
                        <span>${new Date(t.date).toLocaleDateString()}</span>
                    </div>
                </div>
                <div class="transaction-amount ${t.type}">
                    ${t.type === 'income' ? '+' : '-'}$${parseFloat(t.amount).toFixed(2)}
                </div>
            </div>
        `)
            .join('');
    } catch (error) {
        console.error('Error loading transactions:', error);
    }
}

// ===================== Load Dashboard =====================

async function loadDashboard() {
    try {
        const [dashboardResponse, insightsResponse, predictionResponse, enhancementsResponse, advancedResponse, scoreResponse, patternsResponse, comparisonResponse] = await Promise.all([
            fetch(`${API_BASE}/dashboard`),
            fetch(`${API_BASE}/insights`),
            fetch(`${API_BASE}/budget-prediction`),
            fetch(`${API_BASE}/budget-enhancements`),
            fetch(`${API_BASE}/advanced-recommendations`),
            fetch(`${API_BASE}/spending-score`),
            fetch(`${API_BASE}/spending-patterns`),
            fetch(`${API_BASE}/cost-comparison`),
        ]);

        const dashboard = await dashboardResponse.json();
        const insights = await insightsResponse.json();
        const prediction = await predictionResponse.json();
        const enhancements = await enhancementsResponse.json();
        const advanced = await advancedResponse.json();
        const scoreData = await scoreResponse.json();
        const patterns = await patternsResponse.json();
        const comparison = await comparisonResponse.json();

        // Update stats
        document.getElementById('totalExpenses').textContent = `$${dashboard.totalExpenses.toFixed(2)}`;
        document.getElementById('totalIncome').textContent = `$${dashboard.totalIncome.toFixed(2)}`;
        document.getElementById('transactionCount').textContent = dashboard.transactionCount;
        document.getElementById('netBalance').textContent = `$${(dashboard.totalIncome - dashboard.totalExpenses).toFixed(2)}`;
        
        // Update health score
        displayHealthScore(scoreData.score);

        // Draw charts
        drawCategoryChart(dashboard.categoryTotals);
        drawIncomeExpenseChart(dashboard.totalIncome, dashboard.totalExpenses);

        // Display insights
        displayInsights(insights.insights);

        // Display recommendations
        displayRecommendations(insights.recommendations);

        // Display predictions
        displayPrediction(prediction);

        // Display enhancements
        displayEnhancements(enhancements);

        // Display advanced recommendations
        displayAdvancedRecommendations(advanced.recommendations);

        // Display patterns
        displayPatterns(patterns.patterns);

        // Display cost comparison
        displayCostComparison(comparison);
    } catch (error) {
        console.error('Error loading dashboard:', error);
    }
}

// ===================== Charts =====================

let categoryChartInstance = null;
let incomeExpenseChartInstance = null;

function drawCategoryChart(categoryTotals) {
    const ctx = document.getElementById('categoryChart').getContext('2d');

    // Destroy existing chart if it exists
    if (categoryChartInstance) {
        categoryChartInstance.destroy();
    }

    if (Object.keys(categoryTotals).length === 0) {
        ctx.clearRect(0, 0, ctx.canvas.width, ctx.canvas.height);
        return;
    }

    const labels = Object.keys(categoryTotals);
    const data = Object.values(categoryTotals);
    const colors = [
        '#6366f1',
        '#ec4899',
        '#f59e0b',
        '#10b981',
        '#ef4444',
        '#8b5cf6',
        '#06b6d4',
        '#64748b',
    ];

    categoryChartInstance = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels,
            datasets: [
                {
                    data,
                    backgroundColor: colors.slice(0, labels.length),
                    borderColor: '#fff',
                    borderWidth: 2,
                },
            ],
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    position: 'bottom',
                },
            },
        },
    });
}

function drawIncomeExpenseChart(income, expenses) {
    const ctx = document.getElementById('incomeExpenseChart').getContext('2d');

    // Destroy existing chart if it exists
    if (incomeExpenseChartInstance) {
        incomeExpenseChartInstance.destroy();
    }

    incomeExpenseChartInstance = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: ['Income', 'Expenses'],
            datasets: [
                {
                    label: 'Amount',
                    data: [income, expenses],
                    backgroundColor: ['#10b981', '#ef4444'],
                    borderRadius: 4,
                },
            ],
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    display: false,
                },
            },
            scales: {
                y: {
                    beginAtZero: true,
                    ticks: {
                        callback: function (value) {
                            return '$' + value.toFixed(0);
                        },
                    },
                },
            },
        },
    });
}

// ===================== Display Insights & Recommendations =====================

function displayInsights(insights) {
    const container = document.getElementById('insightsList');

    if (!insights || Object.keys(insights).length === 0) {
        container.innerHTML = '<p>No insights yet. Add transactions to see analysis.</p>';
        return;
    }

    const insightItems = [];

    if (insights.totalSpent)
        insightItems.push(`💸 Total Spent: <strong>$${insights.totalSpent}</strong>`);
    if (insights.averageTransaction)
        insightItems.push(`📊 Average Transaction: <strong>$${insights.averageTransaction}</strong>`);
    if (insights.topCategory)
        insightItems.push(`🏆 Top Category: <strong>${insights.topCategory}</strong> ($${insights.topCategoryAmount})`);
    if (insights.weeklyTrend)
        insightItems.push(`📈 Weekly Trend: <strong>${insights.weeklyTrend}</strong> ($${insights.weeklySpending})`);

    container.innerHTML = insightItems.map((item) => `<div class="insight-item">${item}</div>`).join('');
}

function displayRecommendations(recommendations) {
    const container = document.getElementById('recommendationsList');

    if (!recommendations || recommendations.length === 0) {
        container.innerHTML = '<p>Keep tracking your expenses for personalized recommendations!</p>';
        return;
    }

    container.innerHTML = recommendations
        .map((rec) => `<div class="recommendation-item">✨ ${rec}</div>`)
        .join('');
}

function displayPrediction(prediction) {
    const container = document.getElementById('predictionCard');

    if (!prediction || !prediction.prediction) {
        container.innerHTML = '<p>Add more transactions to generate predictions.</p>';
        return;
    }

    let html = `
        <h4>${prediction.prediction}</h4>
        <p class="prediction-confidence">Confidence: ${(prediction.confidence * 100).toFixed(0)}%</p>
        <div class="prediction-stats">
            <div class="prediction-stat">
                <div class="prediction-stat-label">Estimated Monthly</div>
                <div class="prediction-stat-value">$${prediction.estimatedMonthly}</div>
            </div>
            <div class="prediction-stat">
                <div class="prediction-stat-label">Average Weekly</div>
                <div class="prediction-stat-value">$${prediction.averageWeekly || 'N/A'}</div>
            </div>
            <div class="prediction-stat">
                <div class="prediction-stat-label">Trend</div>
                <div class="prediction-stat-value">${prediction.trend}</div>
            </div>
        </div>
    `;

    container.innerHTML = html;
}

function displayEnhancements(enhancements) {
    const container = document.getElementById('enhancementsList');

    if (!enhancements || !enhancements.enhancements || enhancements.enhancements.length === 0) {
        container.innerHTML = `
            <div class="budget-summary">
                <div class="budget-summary-item">
                    <div class="budget-summary-label">Total Income</div>
                    <div class="budget-summary-value">$${(enhancements.totalIncome || 0).toFixed(2)}</div>
                </div>
                <div class="budget-summary-item">
                    <div class="budget-summary-label">Total Expenses</div>
                    <div class="budget-summary-value">$${(enhancements.totalExpenses || 0).toFixed(2)}</div>
                </div>
                <div class="budget-summary-item">
                    <div class="budget-summary-label">Savings Rate</div>
                    <div class="budget-summary-value">${(enhancements.currentSavingsRate || 0).toFixed(1)}%</div>
                </div>
            </div>
            <p>Your budget looks well-balanced! No major areas need adjustment.</p>
        `;
        return;
    }

    let html = `
        <div class="budget-summary">
            <div class="budget-summary-item">
                <div class="budget-summary-label">Total Income</div>
                <div class="budget-summary-value">$${(enhancements.totalIncome || 0).toFixed(2)}</div>
            </div>
            <div class="budget-summary-item">
                <div class="budget-summary-label">Total Expenses</div>
                <div class="budget-summary-value">$${(enhancements.totalExpenses || 0).toFixed(2)}</div>
            </div>
            <div class="budget-summary-item">
                <div class="budget-summary-label">Potential Savings</div>
                <div class="budget-summary-value" style="color: var(--success-color);">$${(enhancements.potentialSavings || 0).toFixed(2)}</div>
            </div>
            <div class="budget-summary-item">
                <div class="budget-summary-label">Current Savings Rate</div>
                <div class="budget-summary-value">${(enhancements.currentSavingsRate || 0).toFixed(1)}%</div>
            </div>
        </div>
    `;

    html += enhancements.enhancements
        .map((enhancement) => `
            <div class="enhancement-item">
                <div class="enhancement-header">
                    <span class="enhancement-category">${enhancement.category}</span>
                    <span class="enhancement-savings">Save $${enhancement.savings}</span>
                </div>
                <div class="enhancement-details">
                    <div class="enhancement-detail">
                        <div class="enhancement-detail-label">Current Spending</div>
                        <div class="enhancement-detail-value">$${enhancement.current}</div>
                    </div>
                    <div class="enhancement-detail">
                        <div class="enhancement-detail-label">Recommended Budget</div>
                        <div class="enhancement-detail-value">$${enhancement.recommended}</div>
                    </div>
                    <div class="enhancement-detail">
                        <div class="enhancement-detail-label">Difference</div>
                        <div class="enhancement-detail-value" style="color: var(--success-color);">-$${enhancement.savings}</div>
                    </div>
                </div>
                <div class="enhancement-action">💡 ${enhancement.action}</div>
            </div>
        `)
        .join('');

    if (enhancements.potentialSavings > 0) {
        html += `
            <div class="enhancement-item" style="border-left-color: var(--success-color);">
                <strong>Total Potential Monthly Savings: $${enhancements.potentialSavings.toFixed(2)} (${enhancements.savingsPercentage.toFixed(1)}% of expenses)</strong>
            </div>
        `;
    }

    container.innerHTML = html;
}

function displayAdvancedRecommendations(recommendations) {
    const container = document.getElementById('advancedRecommendationsList');

    if (!recommendations || recommendations.length === 0) {
        container.innerHTML = '<p>Add more transactions to unlock AI insights.</p>';
        return;
    }

    container.innerHTML = recommendations
        .map((rec) => `<div class="advanced-recommendation-item">${rec}</div>`)
        .join('');
}

function displayHealthScore(score) {
    const scoreEl = document.getElementById('healthScore');
    const barEl = document.getElementById('healthScoreBar');
    
    if (!scoreEl || !barEl) return;
    
    scoreEl.textContent = `${score}/100`;
    
    let fillColor = '#ef4444';
    if (score >= 70) fillColor = '#10b981';
    else if (score >= 50) fillColor = '#f59e0b';
    
    barEl.innerHTML = `<div class="health-score-bar-fill" style="width: ${score}%; background: ${fillColor}; transition: all 0.5s ease;"></div>`;
    
    // Change stat card border color
    scoreEl.parentElement.parentElement.style.borderLeftColor = fillColor;
}

function displayPatterns(patterns) {
    const container = document.getElementById('patternsList');
    
    if (!patterns || patterns.length === 0) {
        container.innerHTML = '<p>More recurring transactions needed to detect spending patterns.</p>';
        return;
    }
    
    container.innerHTML = patterns
        .map((pattern) => `
            <div class="pattern-item">
                <div class="pattern-name">💳 ${pattern.description.charAt(0).toUpperCase() + pattern.description.slice(1)}</div>
                <div class="pattern-details">
                    <div class="pattern-detail">
                        <div class="pattern-detail-label">Frequency</div>
                        <div class="pattern-detail-value">${pattern.frequency}x</div>
                    </div>
                    <div class="pattern-detail">
                        <div class="pattern-detail-label">Average</div>
                        <div class="pattern-detail-value">$${pattern.average}</div>
                    </div>
                    <div class="pattern-detail">
                        <div class="pattern-detail-label">Total</div>
                        <div class="pattern-detail-value">$${pattern.total}</div>
                    </div>
                    <div class="pattern-detail">
                        <div class="pattern-detail-label">Monthly Proj.</div>
                        <div class="pattern-detail-value">$${pattern.monthlyProjection}</div>
                    </div>
                </div>
            </div>
        `)
        .join('');
}

function displayCostComparison(comparison) {
    const container = document.getElementById('costComparisonList');
    
    if (!comparison || Object.keys(comparison).length === 0) {
        container.innerHTML = '<p>Budget comparison data will appear once you have income and expenses.</p>';
        return;
    }
    
    let html = '';
    for (const [category, data] of Object.entries(comparison)) {
        if (data.actual === 0 && data.recommended === 0) continue;
        
        const actualPercent = Math.min((data.actualPercent / data.recommendedPercent) * 100, 100);
        const recommendedPercent = 100;
        
        html += `
            <div class="cost-item">
                <div class="cost-item-header">
                    <span class="cost-category">${category}</span>
                    <span class="cost-status ${data.status.toLowerCase()}">
                        ${data.status === 'Over' ? '⚠️ Over' : (data.status === 'OK' ? '✓ OK' : '✓ Under')}
                    </span>
                </div>
                <div class="cost-bars">
                    <div class="cost-bar-container">
                        <div class="cost-bar-label">Your Spending (${data.actualPercent.toFixed(1)}%)</div>
                        <div class="cost-bar">
                            <div class="cost-bar-fill" style="width: ${actualPercent}%; background: ${data.status === 'Over' ? '#ef4444' : '#10b981'};"></div>
                        </div>
                        <div class="cost-value">$${data.actual}</div>
                    </div>
                    <div class="cost-bar-container">
                        <div class="cost-bar-label">Recommended (${data.recommendedPercent.toFixed(1)}%)</div>
                        <div class="cost-bar">
                            <div class="cost-bar-fill" style="width: ${recommendedPercent}%;"></div>
                        </div>
                        <div class="cost-value">$${data.recommended}</div>
                    </div>
                </div>
            </div>
        `;
    }
    
    container.innerHTML = html;
}

// ===================== Utilities =====================

function showMessage(message, type) {
    const messageEl = document.getElementById('message');
    messageEl.textContent = message;
    messageEl.className = `message ${type}`;

    setTimeout(() => {
        messageEl.className = 'message';
    }, 4000);
}

function initializeGreeting() {
    const hour = new Date().getHours();
    let greeting = '';
    let emoji = '';

    if (hour < 12) {
        greeting = 'Good morning!';
        emoji = '🌅';
    } else if (hour < 18) {
        greeting = 'Good afternoon!';
        emoji = '☀️';
    } else {
        greeting = 'Good evening!';
        emoji = '🌙';
    }

    const greetingEl = document.getElementById('greeting');
    if (greetingEl) {
        greetingEl.innerHTML = `${emoji} ${greeting}`;
    }

    const messageEl = document.getElementById('greetingMessage');
    if (messageEl) {
        const messages = [
            "Let's review your financial progress.",
            'Time to check your spending insights!',
            'Ready to see how your budget is doing?',
            'Let me show you your latest financial update.',
            'Keep tracking - you\'re doing great!'
        ];
        messageEl.textContent = messages[Math.floor(Math.random() * messages.length)];
    }
}
