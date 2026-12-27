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

const MAX_GUESSES = 6;
let guessCount = 0;

function endGame() {
  document.getElementById("city").disabled = true;
  document.querySelector("#guess-form button").disabled = true;
}

loadPuzzle();
async function sendGuess(event) {
  // 1. stop the page from reloading
  event.preventDefault();
  const input = document.getElementById("city");
  const message = document.getElementById("message");

  // 2. send what they typed
  const response = await fetch("/puzzle/today/guess", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ city: input.value }),
  });
  const result = await response.json();

  // 3. unknown city: show why, then stop
  if (!response.ok) {
    message.textContent = result.detail;
    return;
  }
  guessCount=guessCount+1;
  
  // 4. make a row for this guess
  const row = document.createElement("li");
  if (result.correct) {
    row.textContent = `${result.city}: correct!`;
    message.textContent = "You got it!";
  } else {
    row.textContent = `${result.city}: ${result.distance_km} km away, go ${result.direction}`;
    message.textContent=`${MAX_GUESSES-guessCount} guesses remaining`;
  }

  // 5. add it to the list and empty the box
  document.getElementById("guesses").append(row);
  input.value = "";
    // 6. is the game over?
  if (result.correct) {
    endGame();
  } else if (MAX_GUESSES === guessCount) {
    message.textContent = "Out of guesses! Come back tomorrow.";
    endGame();
  }
}

document.getElementById("guess-form").addEventListener("submit", sendGuess);

async function loadCities() {
  const response = await fetch("/cities");
  const names = await response.json();
  const list = document.getElementById("city-list");
  for (const name of names) {
    const option = document.createElement("option");
    option.value = name;
    list.append(option);
  }
}

loadCities();