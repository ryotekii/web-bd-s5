document.addEventListener('DOMContentLoaded', function() {
    const ordersChartEl = document.getElementById('ordersChart');
    const topProduitsChartEl = document.getElementById('topProduitsChart');
    const categChartEl = document.getElementById('categChart');
    const topClientsChartEl = document.getElementById('topClientsChart');

    const colors = ['#012A4A', '#014F86', '#2C7DA0', '#61A5C2', '#89C2D9', '#A9D6E5', '#D1D7DB'];

    if (ordersChartEl) {
        const totalCommandes = parseInt(ordersChartEl.dataset.commandes) || 0;
        const paniersAbandonnes = parseInt(ordersChartEl.dataset.paniers) || 0;

        new Chart(ordersChartEl.getContext('2d'), {
            type: 'doughnut',
            data: {
                labels: ['Commandes finalisées', 'Paniers abandonnés'],
                datasets: [{
                    data: [totalCommandes, paniersAbandonnes],
                    backgroundColor: ['#012A4A', '#D1D7DB'],
                    borderWidth: 0
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: {
                        position: 'bottom'
                    }
                }
            }
        });
    }

    if (categChartEl) {
        const labels = JSON.parse(categChartEl.dataset.labels || '[]');
        const values = JSON.parse(categChartEl.dataset.values || '[]');

        new Chart(categChartEl.getContext('2d'), {
            type: 'pie',
            data: {
                labels: labels,
                datasets: [{
                    data: values,
                    backgroundColor: colors.slice(0, labels.length),
                    borderWidth: 0
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: {
                        position: 'bottom'
                    }
                }
            }
        });
    }

    if (topProduitsChartEl) {
        const labels = JSON.parse(topProduitsChartEl.dataset.labels || '[]');
        const ventes = JSON.parse(topProduitsChartEl.dataset.ventes || '[]');

        new Chart(topProduitsChartEl.getContext('2d'), {
            type: 'bar',
            data: {
                labels: labels,
                datasets: [{
                    label: 'Quantité vendue',
                    data: ventes,
                    backgroundColor: '#012A4A',
                    borderRadius: 10
                }]
            },
            options: {
                responsive: true,
                indexAxis: 'y',
                plugins: {
                    legend: {
                        display: false
                    }
                },
                scales: {
                    x: {
                        beginAtZero: true
                    }
                }
            }
        });
    }

    if (topClientsChartEl) {
        const labels = JSON.parse(topClientsChartEl.dataset.labels || '[]');
        const revenus = JSON.parse(topClientsChartEl.dataset.revenus || '[]');

        new Chart(topClientsChartEl.getContext('2d'), {
            type: 'bar',
            data: {
                labels: labels,
                datasets: [{
                    label: 'Revenu (€)',
                    data: revenus,
                    backgroundColor: '#2C7DA0',
                    borderRadius: 10
                }]
            },
            options: {
                responsive: true,
                indexAxis: 'y',
                plugins: {
                    legend: {
                        display: false
                    }
                },
                scales: {
                    x: {
                        beginAtZero: true
                    }
                }
            }
        });
    }
});
