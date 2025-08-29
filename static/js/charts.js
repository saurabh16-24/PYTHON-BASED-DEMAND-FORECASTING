// Chart.js utilities and configurations for AI Demand Forecasting Portal

// Global Chart.js configuration
Chart.defaults.font.family = "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif";
Chart.defaults.font.size = 12;
Chart.defaults.color = '#6c757d';

// Common chart options
const commonChartOptions = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
        legend: {
            labels: {
                usePointStyle: true,
                padding: 20
            }
        }
    },
    elements: {
        point: {
            radius: 4,
            hoverRadius: 6
        },
        line: {
            tension: 0.1
        }
    }
};

// Color palette for charts
const chartColors = {
    primary: 'rgb(75, 192, 192)',
    secondary: 'rgb(255, 99, 132)',
    success: 'rgb(54, 162, 235)',
    warning: 'rgb(255, 205, 86)',
    info: 'rgb(153, 102, 255)',
    light: 'rgb(201, 203, 207)',
    dark: 'rgb(102, 102, 102)'
};

const chartColorPalette = [
    'rgba(75, 192, 192, 0.8)',
    'rgba(255, 99, 132, 0.8)',
    'rgba(54, 162, 235, 0.8)',
    'rgba(255, 205, 86, 0.8)',
    'rgba(153, 102, 255, 0.8)',
    'rgba(201, 203, 207, 0.8)',
    'rgba(102, 102, 102, 0.8)'
];

// Utility functions
const ChartUtils = {
    // Format numbers for display
    formatNumber: function(num, decimals = 2) {
        if (num === null || num === undefined) return 'N/A';
        return Number(num).toLocaleString('en-US', {
            minimumFractionDigits: decimals,
            maximumFractionDigits: decimals
        });
    },

    // Format currency
    formatCurrency: function(amount, currency = 'USD') {
        if (amount === null || amount === undefined) return 'N/A';
        return new Intl.NumberFormat('en-US', {
            style: 'currency',
            currency: currency
        }).format(amount);
    },

    // Format percentage
    formatPercentage: function(value, decimals = 1) {
        if (value === null || value === undefined) return 'N/A';
        return `${Number(value).toFixed(decimals)}%`;
    },

    // Generate random colors for charts
    generateColors: function(count) {
        const colors = [];
        for (let i = 0; i < count; i++) {
            colors.push(chartColorPalette[i % chartColorPalette.length]);
        }
        return colors;
    },

    // Create gradient background for charts
    createGradient: function(ctx, startColor, endColor) {
        const gradient = ctx.createLinearGradient(0, 0, 0, 400);
        gradient.addColorStop(0, startColor);
        gradient.addColorStop(1, endColor);
        return gradient;
    },

    // Animate chart loading
    animateChart: function(chart, duration = 1000) {
        const originalData = chart.data.datasets[0].data;
        const animatedData = originalData.map(() => 0);
        
        chart.data.datasets[0].data = animatedData;
        chart.update();
        
        let currentIndex = 0;
        const interval = setInterval(() => {
            if (currentIndex < originalData.length) {
                animatedData[currentIndex] = originalData[currentIndex];
                chart.update('none');
                currentIndex++;
            } else {
                clearInterval(interval);
            }
        }, duration / originalData.length);
    },

    // Export chart as image
    exportChart: function(chart, filename = 'chart.png') {
        const link = document.createElement('a');
        link.download = filename;
        link.href = chart.toBase64Image();
        link.click();
    },

    // Print chart
    printChart: function(chart) {
        const printWindow = window.open('', '_blank');
        printWindow.document.write(`
            <html>
                <head>
                    <title>Chart Print</title>
                    <style>
                        body { margin: 0; padding: 20px; }
                        img { max-width: 100%; height: auto; }
                    </style>
                </head>
                <body>
                    <img src="${chart.toBase64Image()}" alt="Chart">
                </body>
            </html>
        `);
        printWindow.document.close();
        printWindow.print();
    }
};

// Chart type configurations
const ChartConfigs = {
    // Line chart configuration
    line: {
        ...commonChartOptions,
        scales: {
            x: {
                grid: {
                    display: false
                },
                ticks: {
                    maxRotation: 45
                }
            },
            y: {
                beginAtZero: true,
                grid: {
                    color: 'rgba(0, 0, 0, 0.1)'
                }
            }
        }
    },

    // Bar chart configuration
    bar: {
        ...commonChartOptions,
        scales: {
            x: {
                grid: {
                    display: false
                }
            },
            y: {
                beginAtZero: true,
                grid: {
                    color: 'rgba(0, 0, 0, 0.1)'
                }
            }
        }
    },

    // Doughnut chart configuration
    doughnut: {
        ...commonChartOptions,
        cutout: '60%',
        plugins: {
            legend: {
                position: 'bottom'
            }
        }
    },

    // Pie chart configuration
    pie: {
        ...commonChartOptions,
        plugins: {
            legend: {
                position: 'right'
            }
        }
    }
};

// Predefined chart templates
const ChartTemplates = {
    // Demand forecast chart
    demandForecast: function(ctx, data) {
        return new Chart(ctx, {
            type: 'line',
            data: {
                labels: data.labels || [],
                datasets: [{
                    label: 'Historical Demand',
                    data: data.historical || [],
                    borderColor: chartColors.primary,
                    backgroundColor: 'rgba(75, 192, 192, 0.1)',
                    fill: true
                }, {
                    label: 'Forecasted Demand',
                    data: data.forecast || [],
                    borderColor: chartColors.secondary,
                    backgroundColor: 'rgba(255, 99, 132, 0.1)',
                    borderDash: [5, 5],
                    fill: false
                }]
            },
            options: ChartConfigs.line
        });
    },

    // Price elasticity chart
    priceElasticity: function(ctx, data) {
        return new Chart(ctx, {
            type: 'bar',
            data: {
                labels: data.labels || [],
                datasets: [{
                    label: 'Price Elasticity',
                    data: data.values || [],
                    backgroundColor: data.values.map(value => 
                        Math.abs(value) > 1 ? 'rgba(255, 99, 132, 0.8)' : 'rgba(75, 192, 192, 0.8)'
                    ),
                    borderColor: data.values.map(value => 
                        Math.abs(value) > 1 ? 'rgb(255, 99, 132)' : 'rgb(75, 192, 192)'
                    ),
                    borderWidth: 1
                }]
            },
            options: ChartConfigs.bar
        });
    },

    // Pricing strategy distribution
    pricingStrategy: function(ctx, data) {
        return new Chart(ctx, {
            type: 'doughnut',
            data: {
                labels: data.labels || [],
                datasets: [{
                    data: data.values || [],
                    backgroundColor: ChartUtils.generateColors(data.values.length),
                    borderWidth: 2,
                    borderColor: '#fff'
                }]
            },
            options: ChartConfigs.doughnut
        });
    }
};

// Event handlers for chart interactions
document.addEventListener('DOMContentLoaded', function() {
    // Add export functionality to charts
    const charts = document.querySelectorAll('canvas');
    charts.forEach(canvas => {
        const chart = Chart.getChart(canvas);
        if (chart) {
            // Add right-click context menu for export
            canvas.addEventListener('contextmenu', function(e) {
                e.preventDefault();
                const menu = document.createElement('div');
                menu.className = 'dropdown-menu show';
                menu.style.position = 'absolute';
                menu.style.left = e.pageX + 'px';
                menu.style.top = e.pageY + 'px';
                menu.innerHTML = `
                    <a class="dropdown-item" href="#" onclick="ChartUtils.exportChart(${chart.id}, 'chart.png')">
                        <i class="fas fa-download me-2"></i>Export as PNG
                    </a>
                    <a class="dropdown-item" href="#" onclick="ChartUtils.printChart(${chart.id})">
                        <i class="fas fa-print me-2"></i>Print Chart
                    </a>
                `;
                document.body.appendChild(menu);
                
                // Remove menu when clicking elsewhere
                setTimeout(() => {
                    document.body.removeChild(menu);
                }, 3000);
            });
        }
    });
});

// Export utilities for global use
window.ChartUtils = ChartUtils;
window.ChartConfigs = ChartConfigs;
window.ChartTemplates = ChartTemplates;
