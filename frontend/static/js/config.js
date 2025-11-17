// Application configuration
const CONFIG = {
    API_BASE_URL: window.API_BASE_URL || 'http://localhost:8000',
    FRONTEND_URL: window.FRONTEND_URL || 'http://localhost:8080',
    AUTH0_DOMAIN: window.AUTH0_DOMAIN || '',
    AUTH0_CLIENT_ID: window.AUTH0_CLIENT_ID || '',
    AUTH0_CALLBACK_URL: window.AUTH0_CALLBACK_URL || '',
    AUTH0_AUDIENCE: window.AUTH0_AUDIENCE || ''
};

// Period configuration
const PERIOD_CONFIG = {
    "1_month": { freq: "daily", label: "30 derniers jours", days: 30 },
    "3_months": { freq: "daily", label: "3 derniers mois", days: 90 },
    "6_months": { freq: "daily", label: "6 derniers mois", days: 180 },
    "year_to_date": { freq: "daily", label: "Année en cours", days: 365 },
    "12_months": { freq: "monthly", label: "1 an", days: 365 },
    "24_months": { freq: "daily", label: "24 derniers mois", days: 730 }
};

// Chart colors
const CHART_COLORS = {
    shared_consumption: "#e76f51",
    residual_off_take: "#f4a261",
    shared_injection: "#264653",
    residual_injection: "#2a9d8f"
};

// Chart labels
const CHART_LABELS = [
    "Consommation partagée",
    "Consommation résiduelle",
    "Injection partagée",
    "Injection résiduelle"
];

