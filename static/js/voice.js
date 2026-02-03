function startVoice() {
  const lang = document.getElementById("lang").value;
  const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;

  if (!SpeechRecognition) {
    alert("Speech Recognition not supported");
    return;
  }

  const recognition = new SpeechRecognition();
  recognition.lang = lang;
  recognition.start();

  recognition.onresult = (event) => {
    document.getElementById("ingredients").value =
      event.results[0][0].transcript;
  };
}

function recommend() {
  fetch("/recommend", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      ingredients: document.getElementById("ingredients").value,
      cuisine: document.getElementById("cuisine").value,
      top_n: 5
    })
  })
  .then(res => {
    if (!res.ok) throw new Error("Server error");
    return res.json();
  })
  .then(data => {
    const ul = document.getElementById("results");
    ul.innerHTML = "";

    if (!data.length) {
      ul.innerHTML = "<li>No recipes found</li>";
      speak("No recipes found");
      return;
    }

    data.forEach(item => {
      const li = document.createElement("li");
      li.innerHTML = `
        <strong>${item.Title}</strong><br>
        Dish Type: ${item.Dish_Type}<br>
        Cuisine: ${item.Cuisine}<br>
        Ingredients: ${item.Ingredients}<br>
        Score: ${item.Score}
      `;
      ul.appendChild(li);
      speak(item.Title);
    });
  })
  .catch(err => {
    console.error(err);
    alert("Backend not responding. Check Flask.");
  });
}

function speak(text) {
  const msg = new SpeechSynthesisUtterance(text);
  msg.lang = document.getElementById("lang").value;
  speechSynthesis.speak(msg);
}
