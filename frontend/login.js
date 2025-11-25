// ===================== Login Page JavaScript =====================

// Simple in-memory user database (in production, use a real database)
const users = {
    'demo': {
        username: 'demo',
        password: 'demo123',
        email: 'demo@budgettracker.com'
    }
};

// Toggle between login and signup forms
function toggleSignupForm() {
    const loginBox = document.querySelector('.login-box');
    const signupBox = document.getElementById('signupBox');
    
    loginBox.style.display = loginBox.style.display === 'none' ? 'block' : 'none';
    signupBox.style.display = signupBox.style.display === 'none' ? 'block' : 'none';
}

// Toggle password visibility
function togglePassword() {
    const passwordInput = document.getElementById('password');
    const type = passwordInput.getAttribute('type') === 'password' ? 'text' : 'password';
    passwordInput.setAttribute('type', type);
}

// Fill demo credentials
function fillDemoCredentials() {
    document.getElementById('username').value = 'demo';
    document.getElementById('password').value = 'demo123';
    document.getElementById('username').focus();
}

// Validate email format
function isValidEmail(email) {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
}

// Validate password strength
function isStrongPassword(password) {
    return password.length >= 6;
}

// Handle login form submission
document.getElementById('loginForm').addEventListener('submit', function(e) {
    e.preventDefault();
    
    const username = document.getElementById('username').value.trim();
    const password = document.getElementById('password').value;
    const rememberMe = document.getElementById('rememberMe').checked;
    
    // Clear previous messages
    document.getElementById('formError').textContent = '';
    document.getElementById('formSuccess').textContent = '';
    
    // Validate inputs
    if (!username || !password) {
        document.getElementById('formError').textContent = 'Please enter both username and password';
        return;
    }
    
    // Check credentials
    const user = users[username];
    if (!user || user.password !== password) {
        document.getElementById('formError').textContent = 'Invalid username or password';
        return;
    }
    
    // Success - store session
    const sessionData = {
        username: user.username,
        email: user.email,
        loginTime: new Date().toISOString()
    };
    
    // Store in session storage
    sessionStorage.setItem('user', JSON.stringify(sessionData));
    
    // Store in local storage if "Remember me" is checked
    if (rememberMe) {
        localStorage.setItem('rememberedUsername', username);
    } else {
        localStorage.removeItem('rememberedUsername');
    }
    
    // Show success message
    document.getElementById('formSuccess').textContent = 'Login successful! Redirecting...';
    
    // Redirect to dashboard after 1 second
    setTimeout(() => {
        window.location.href = 'dashboard.html';
    }, 1000);
});

// Handle signup form submission
document.getElementById('signupForm').addEventListener('submit', function(e) {
    e.preventDefault();
    
    const username = document.getElementById('signupUsername').value.trim();
    const email = document.getElementById('signupEmail').value.trim();
    const password = document.getElementById('signupPassword').value;
    const confirmPassword = document.getElementById('signupConfirmPassword').value;
    
    // Clear previous messages
    document.getElementById('signupFormError').textContent = '';
    document.getElementById('signupFormSuccess').textContent = '';
    document.getElementById('signupUsernameError').textContent = '';
    document.getElementById('signupEmailError').textContent = '';
    document.getElementById('signupPasswordError').textContent = '';
    document.getElementById('signupConfirmPasswordError').textContent = '';
    
    let isValid = true;
    
    // Validate username
    if (!username || username.length < 3) {
        document.getElementById('signupUsernameError').textContent = 'Username must be at least 3 characters';
        isValid = false;
    }
    
    if (users[username]) {
        document.getElementById('signupUsernameError').textContent = 'Username already exists';
        isValid = false;
    }
    
    // Validate email
    if (!email || !isValidEmail(email)) {
        document.getElementById('signupEmailError').textContent = 'Please enter a valid email address';
        isValid = false;
    }
    
    // Validate password
    if (!password || !isStrongPassword(password)) {
        document.getElementById('signupPasswordError').textContent = 'Password must be at least 6 characters';
        isValid = false;
    }
    
    // Validate confirm password
    if (password !== confirmPassword) {
        document.getElementById('signupConfirmPasswordError').textContent = 'Passwords do not match';
        isValid = false;
    }
    
    if (!isValid) {
        return;
    }
    
    // Create new user
    users[username] = {
        username: username,
        email: email,
        password: password
    };
    
    // Show success message
    document.getElementById('signupFormSuccess').textContent = 'Account created successfully! Logging in...';
    
    // Auto-login after 1.5 seconds
    setTimeout(() => {
        const sessionData = {
            username: username,
            email: email,
            loginTime: new Date().toISOString()
        };
        
        sessionStorage.setItem('user', JSON.stringify(sessionData));
        window.location.href = 'dashboard.html';
    }, 1500);
});

// Check if user is already logged in
function checkLogin() {
    const user = sessionStorage.getItem('user');
    if (user) {
        // User is already logged in, redirect to dashboard
        window.location.href = 'dashboard.html';
    }
}

// Load remembered username
function loadRememberedUsername() {
    const rememberedUsername = localStorage.getItem('rememberedUsername');
    if (rememberedUsername) {
        document.getElementById('username').value = rememberedUsername;
        document.getElementById('password').focus();
    }
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    checkLogin();
    loadRememberedUsername();
});

// Logout function
function logout() {
    sessionStorage.removeItem('user');
    localStorage.removeItem('rememberedUsername');
    window.location.href = 'login.html';
}
