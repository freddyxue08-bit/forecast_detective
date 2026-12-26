async function loadPuzzle() {
  const response = await fetch("/puzzle/today");
  const puzzle = await response.json();
  const clues = puzzle.clues;

  document.getElementById("hottest").textContent = `${clues.hottest.temp_c} °C on ${clues.hottest.date}`;
  document.getElementById("coldest").textContent = `${clues.coldest.temp_c} °C on ${clues.coldest.date}`;
  document.getElementById("rain").textContent = `${clues.total_rain_mm}mm`;
  document.getElementById("daylight").textContent = `${clues.daylight_hours.shortest} to ${clues.daylight_hours.longest} hours`;
  

  drawChart(clues.monthly_avg_high_c);
}

function drawChart(temps) {
  new Chart(document.getElementById("chart"), {
    type: "line",
    data: {
      labels: ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"],
      datasets: [{ label: "Average high (°C)", data: temps }],
    },
  });
}

loadPuzzle();