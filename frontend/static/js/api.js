// API client
class APIClient {
    constructor(baseURL) {
        this.baseURL = baseURL;
    }
    
    async request(endpoint, options = {}) {
        const token = localStorage.getItem('access_token');
        const headers = {
            'Content-Type': 'application/json',
            ...options.headers
        };
        
        if (token) {
            headers['Authorization'] = `Bearer ${token}`;
        }
        
        const response = await fetch(`${this.baseURL}${endpoint}`, {
            ...options,
            headers
        });
        
        if (response.status === 401) {
            // Token expired, redirect to login
            localStorage.removeItem('access_token');
            window.location.href = '/login';
            return;
        }
        
        if (!response.ok) {
            const error = await response.json().catch(() => ({ detail: 'Unknown error' }));
            throw new Error(error.detail || `HTTP ${response.status}`);
        }
        
        return response.json();
    }
    
    async getConsumptionData(ean, startTs, endTs, freq, limit = 10000) {
        const params = new URLSearchParams({
            ean,
            start_ts: startTs,
            end_ts: endTs,
            freq,
            limit: limit.toString()
        });
        
        return this.request(`/api/v1/consumption?${params}`);
    }
    
    async getCurrentUser() {
        return this.request('/api/v1/auth/me');
    }
}

const api = new APIClient(CONFIG.API_BASE_URL);

