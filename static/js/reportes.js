/* =============================================
   PULSE CONTACTS — reportes.js
   Gráficos con Chart.js
   ============================================= */
document.addEventListener('DOMContentLoaded', () => {
  if (typeof REPORTE === 'undefined') return;

  Chart.defaults.color = '#8888aa';
  Chart.defaults.font.family = "'Nunito', sans-serif";

  // ── Línea: contactos por mes ──
  const lineCtx = document.getElementById('lineChart');
  if (lineCtx) {
    new Chart(lineCtx, {
      type: 'line',
      data: {
        labels: REPORTE.porMes.map(m => m.mes),
        datasets: [{
          label: 'Contactos',
          data: REPORTE.porMes.map(m => m.cantidad),
          borderColor: '#b06fff',
          backgroundColor: 'rgba(176,111,255,0.15)',
          tension: 0.4, fill: true,
          pointBackgroundColor: '#b06fff',
          pointRadius: 5, pointHoverRadius: 7,
        }]
      },
      options: {
        responsive: true, maintainAspectRatio: false,
        plugins: { legend: { labels: { color: '#eeeeff' } } },
        scales: {
          x: { ticks: { color: '#8888aa' }, grid: { color: 'rgba(255,255,255,0.05)' } },
          y: { ticks: { color: '#8888aa' }, grid: { color: 'rgba(255,255,255,0.05)' }, beginAtZero: true }
        }
      }
    });
  }

  // ── Donut: favoritos vs resto ──
  const donutCtx = document.getElementById('donutChart');
  if (donutCtx) {
    new Chart(donutCtx, {
      type: 'doughnut',
      data: {
        labels: ['Favoritos', 'Resto'],
        datasets: [{
          data: [REPORTE.favoritos || 0, REPORTE.resto || 0],
          backgroundColor: ['#ff6fa3', '#8b2fc9'],
          borderColor: ['#ff6fa3', '#8b2fc9'],
          borderWidth: 2,
        }]
      },
      options: {
        responsive: false,
        cutout: '65%',
        plugins: { legend: { display: false } }
      }
    });
  }
});
