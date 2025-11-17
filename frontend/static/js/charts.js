// Chart utilities
class ChartManager {
    constructor() {
        this.charts = {};
    }
    
    createBarChart(canvasId, labels, datasets, title) {
        const ctx = document.getElementById(canvasId);
        if (!ctx) return null;
        
        // Destroy existing chart if any
        if (this.charts[canvasId]) {
            this.charts[canvasId].destroy();
        }
        
        this.charts[canvasId] = new Chart(ctx, {
            type: 'bar',
            data: {
                labels: labels,
                datasets: datasets
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    title: {
                        display: true,
                        text: title
                    },
                    legend: {
                        display: true,
                        position: 'top'
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        title: {
                            display: true,
                            text: 'kWh'
                        }
                    }
                },
                onClick: (event, elements) => {
                    if (elements.length > 0 && canvasId === 'daily-chart') {
                        const index = elements[0].index;
                        const date = labels[index];
                        this.onDailyChartClick(date);
                    }
                }
            }
        });
        
        return this.charts[canvasId];
    }
    
    onDailyChartClick(date) {
        // Emit custom event for hourly data loading
        window.dispatchEvent(new CustomEvent('dailyChartClick', { detail: { date } }));
    }
    
    updateChart(canvasId, labels, datasets) {
        if (this.charts[canvasId]) {
            this.charts[canvasId].data.labels = labels;
            this.charts[canvasId].data.datasets = datasets;
            this.charts[canvasId].update();
        }
    }
    
    prepareDatasets(data) {
        return [
            {
                label: CHART_LABELS[0],
                data: data.shared_consumption || [],
                backgroundColor: CHART_COLORS.shared_consumption,
                borderColor: CHART_COLORS.shared_consumption,
                borderWidth: 1
            },
            {
                label: CHART_LABELS[1],
                data: data.residual_off_take || [],
                backgroundColor: CHART_COLORS.residual_off_take,
                borderColor: CHART_COLORS.residual_off_take,
                borderWidth: 1
            },
            {
                label: CHART_LABELS[2],
                data: data.shared_injection || [],
                backgroundColor: CHART_COLORS.shared_injection,
                borderColor: CHART_COLORS.shared_injection,
                borderWidth: 1
            },
            {
                label: CHART_LABELS[3],
                data: data.residual_injection || [],
                backgroundColor: CHART_COLORS.residual_injection,
                borderColor: CHART_COLORS.residual_injection,
                borderWidth: 1
            }
        ];
    }
}

const chartManager = new ChartManager();

