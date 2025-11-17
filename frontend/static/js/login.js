// Login functionality
document.addEventListener('DOMContentLoaded', () => {
    const loginButton = document.getElementById('login-button');
    
    loginButton.addEventListener('click', () => {
        // Redirect to Auth0 login
        const authUrl = `${CONFIG.API_BASE_URL}/api/v1/auth/login`;
        window.location.href = authUrl;
    });
    
    // Check if already authenticated
    const token = localStorage.getItem('access_token');
    if (token) {
        window.location.href = '/dashboard';
    }
});

