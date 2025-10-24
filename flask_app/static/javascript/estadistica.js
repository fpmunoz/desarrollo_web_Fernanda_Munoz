let botonInicio = document.getElementById("volverHome");

botonInicio.addEventListener("click", () => {
    window.location.href = "/"
});


fetch("/linea-stats")
  .then(response => response.json())
  .then(data => {
    const fechas = data.map(item => {
      const date = new Date(item.fecha);
      return date.toLocaleDateString('es-ES', { day: '2-digit', month: '2-digit' });
    });
    const totales = data.map(item => item.total);

    Highcharts.chart("lineaStats", {
      chart: {
        type: "line",
        backgroundColor: "#f8f9fa",
      },
      title: {
        text: "Avisos de Adopción en los últimos 30 días"
      },
      xAxis: {
        categories: fechas,
        title: { text: "Fecha" },
        labels: { rotation: -45 }
      },
      yAxis: {
        title: { text: "Cantidad de Avisos" },
        allowDecimals: false
      },
      series: [{
        name: "Avisos",
        data: totales,
        color: "#007BFF"
      }],
      legend: { enabled: false }
    });
  })
  .catch(err => console.error("Error al cargar datos:", err));


  fetch("/torta-stats")
  .then(response => response.json())
  .then(data => {
    const chartData = data.map(item => ({
      name: item.tipo.charAt(0).toUpperCase() + item.tipo.slice(1),
      y: item.total
    }));

    Highcharts.chart("tortaStats", {
      chart: {
        type: "pie",
        backgroundColor: "#f8f9fa"
      },
      title: {
        text: "Proporción de Avisos por Tipo de Animal"
      },
      tooltip: {
        pointFormat: "{series.name}: <b>{point.percentage:.1f}%</b> ({point.y} avisos)"
      },
      accessibility: {
        point: {
          valueSuffix: "%"
        }
      },
      plotOptions: {
        pie: {
          allowPointSelect: true,
          cursor: "pointer",
          dataLabels: {
            enabled: true,
            format: "<b>{point.name}</b>: {point.percentage:.1f} %"
          }
        }
      },
      series: [{
        name: "Porcentaje",
        colorByPoint: true,
        data: chartData
      }]
    });
  })
  .catch(err => console.error("Error al cargar datos:", err));


  fetch("/barras-stats")
  .then(response => response.json())
  .then(data => {
    const mesesNombres = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"];

    const meses = [...new Set(data.map(item => `${mesesNombres[item.mes - 1]} ${item.anio}`))];
    const perros = new Array(meses.length).fill(0);
    const gatos = new Array(meses.length).fill(0);

    data.forEach(item => {
      const mesEtiqueta = `${mesesNombres[item.mes - 1]} ${item.anio}`;
      const idx = meses.indexOf(mesEtiqueta);
      if (item.tipo.toLowerCase() === "perro") perros[idx] = item.total;
      else if (item.tipo.toLowerCase() === "gato") gatos[idx] = item.total;
    });

    Highcharts.chart("barrasStats", {
      chart: {
        type: "column",
        backgroundColor: "#f8f9fa"
      },
      title: {
        text: "Avisos de Adopción por Mes"
      },
      xAxis: {
        categories: meses,
        title: { text: "Mes" }
      },
      yAxis: {
        min: 0,
        title: { text: "Cantidad de Avisos" },
        allowDecimals: false
      },
      tooltip: {
        shared: true,
        headerFormat: "<b>{point.key}</b><br/>"
      },
      plotOptions: {
        column: {
          pointPadding: 0.2,
          borderWidth: 0
        }
      },
      series: [
        {
          name: "Perros",
          data: perros,
          color: "#007BFF"
        },
        {
          name: "Gatos",
          data: gatos,
          color: "#FC2865"
        }
      ]
    });
  })
  .catch(err => console.error("Error al cargar datos:", err));