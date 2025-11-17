// Dashboard main logic
let currentEan = '';
let currentPeriod = '6_months';

document.addEventListener('DOMContentLoaded', async () => {
    // Check authentication
    const token = localStorage.getItem('access_token');
    if (!token) {
        window.location.href = '/login';
        return;
    }
    
    // Initialize dashboard
    await initializeDashboard();
    
    // Event listeners
    document.getElementById('period-select').addEventListener('change', async (e) => {
        currentPeriod = e.target.value;
        await loadData();
    });
    
    document.getElementById('ean-select').addEventListener('change', async (e) => {
        currentEan = e.target.value;
        await loadData();
    });
    
    // Listen for daily chart clicks
    window.addEventListener('dailyChartClick', async (e) => {
        const date = e.detail.date;
        await loadHourlyData(date);
    });
});

async function initializeDashboard() {
    try {
        // Load EANs (simplified - in production, fetch from API)
        const eanSelect = document.getElementById('ean-select');
        eanSelect.innerHTML = '<option value="">Sélectionnez un EAN</option>';
        // TODO: Fetch EANs from API based on user
        
        // Load initial data
        await loadData();
    } catch (error) {
        console.error('Error initializing dashboard:', error);
        showError('Erreur lors de l\'initialisation du dashboard');
    }
}

async function loadData() {
    if (!currentEan) return;
    
    try {
        showLoading(true);
        
        const period = PERIOD_CONFIG[currentPeriod];
        const { startTs, endTs } = getTimestamps(currentPeriod);
        
        // Load monthly data
        const monthlyData = await api.getConsumptionData(
            currentEan,
            startTs,
            endTs,
            'MONTH',
            1000
        );
        
        // Load daily data
        const dailyData = await api.getConsumptionData(
            currentEan,
            startTs,
            endTs,
            'DAY',
            1000
        );
        
        // Process and display data
        processAndDisplayData(monthlyData, dailyData);
        
    } catch (error) {
        console.error('Error loading data:', error);
        showError('Erreur lors du chargement des données');
    } finally {
        showLoading(false);
    }
}

function processAndDisplayData(monthlyData, dailyData) {
    // Process monthly data
    const monthlyProcessed = processConsumptionData(monthlyData);
    chartManager.createBarChart(
        'monthly-chart',
        monthlyProcessed.labels,
        chartManager.prepareDatasets(monthlyProcessed),
        'Résumé mensuel'
    );
    
    // Process daily data
    const dailyProcessed = processConsumptionData(dailyData);
    chartManager.createBarChart(
        'daily-chart',
        dailyProcessed.labels,
        chartManager.prepareDatasets(dailyProcessed),
        'Résumé quotidien'
    );
    
    // Update stats
    updateStats(monthlyProcessed);
}

function processConsumptionData(data) {
    const labels = [];
    const sharedConsumption = [];
    const residualOffTake = [];
    const sharedInjection = [];
    const residualInjection = [];
    
    const grouped = {};
    
    data.data.forEach(item => {
        const date = item.brussels_datetime.split('T')[0];
        if (!grouped[date]) {
            grouped[date] = {
                shared_consumption: 0,
                residual_off_take: 0,
                shared_injection: 0,
                residual_injection: 0
            };
        }
        
        const volumeType = item.volume_type;
        if (grouped[date][volumeType] !== undefined) {
            grouped[date][volumeType] += item.volume_value;
        }
    });
    
    Object.keys(grouped).sort().forEach(date => {
        labels.push(date);
        sharedConsumption.push(Math.round(grouped[date].shared_consumption * 100) / 100);
        residualOffTake.push(Math.round(grouped[date].residual_off_take * 100) / 100);
        sharedInjection.push(Math.round(Math.abs(grouped[date].shared_injection) * 100) / 100);
        residualInjection.push(Math.round(Math.abs(grouped[date].residual_injection) * 100) / 100);
    });
    
    return {
        labels,
        shared_consumption: sharedConsumption,
        residual_off_take: residualOffTake,
        shared_injection: sharedInjection,
        residual_injection: residualInjection
    };
}

function updateStats(data) {
    const totalSharedConsumption = data.shared_consumption.reduce((a, b) => a + b, 0);
    const totalResidualOffTake = data.residual_off_take.reduce((a, b) => a + b, 0);
    const totalSharedInjection = data.shared_injection.reduce((a, b) => a + b, 0);
    const totalResidualInjection = data.residual_injection.reduce((a, b) => a + b, 0);
    
    document.getElementById('stat-shared-consumption').textContent = formatEnergy(totalSharedConsumption);
    document.getElementById('stat-residual-offtake').textContent = formatEnergy(totalResidualOffTake);
    document.getElementById('stat-shared-injection').textContent = formatEnergy(totalSharedInjection);
    document.getElementById('stat-residual-injection').textContent = formatEnergy(totalResidualInjection);
}

function formatEnergy(value) {
    if (value > 1000) {
        return `${(value / 1000).toFixed(2)} MWh`;
    }
    return `${value.toFixed(2)} kWh`;
}

function getTimestamps(period) {
    const config = PERIOD_CONFIG[period];
    const end = new Date();
    const start = new Date();
    start.setDate(start.getDate() - config.days);
    
    return {
        startTs: start.toISOString().split('T')[0],
        endTs: end.toISOString().split('T')[0]
    };
}

async function loadHourlyData(date) {
    try {
        const startTs = `${date}T00:00:00`;
        const endTs = `${date}T23:59:59`;
        
        const hourlyData = await api.getConsumptionData(
            currentEan,
            startTs,
            endTs,
            'HOUR',
            100
        );
        
        const processed = processConsumptionData(hourlyData);
        chartManager.createBarChart(
            'hourly-chart',
            processed.labels,
            chartManager.prepareDatasets(processed),
            `Données horaires - ${date}`
        );
        
        document.getElementById('hourly-chart-container').style.display = 'block';
    } catch (error) {
        console.error('Error loading hourly data:', error);
    }
}

function showLoading(show) {
    // Implement loading indicator
}

function showError(message) {
    // Implement error display
    alert(message);
}

