<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Phishing Detector</title>
  <style>
    body {
      font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
      background: linear-gradient(135deg, #667eea, #764ba2);
      color: #fff;
      text-align: center;
      padding: 50px;
      margin: 0;
    }

    h1 {
      font-size: 2.5rem;
      margin-bottom: 20px;
    }

    .container {
      background: rgba(255, 255, 255, 0.15);
      padding: 30px;
      border-radius: 20px;
      max-width: 500px;
      margin: auto;
      box-shadow: 0px 8px 20px rgba(0,0,0,0.3);
    }

    input {
      width: 80%;
      padding: 12px;
      border-radius: 10px;
      border: none;
      outline: none;
      font-size: 1rem;
      margin-bottom: 20px;
    }

    button {
      background: #ff9800;
      border: none;
      padding: 12px 25px;
      font-size: 1rem;
      border-radius: 12px;
      cursor: pointer;
      transition: all 0.3s ease;
      color: white;
    }

    button:hover {
      background: #e68900;
      transform: scale(1.05);
    }

    .result {
      margin-top: 20px;
      padding: 15px;
      border-radius: 12px;
      font-size: 1.2rem;
      font-weight: bold;
      display: none;
    }

    .legit {
      background: rgba(76, 175, 80, 0.9);
    }

    .suspicious {
      background: rgba(244, 67, 54, 0.9);
    }

    footer {
      margin-top: 40px;
      font-size: 1rem;
      font-weight: bold;
      color: #f1f1f1;
    }
  </style>
</head>
<body>
  <div class="container">
    <h1>🔍 Phishing URL Detector</h1>
    <input type="text" id="urlInput" placeholder="Enter a URL to check...">
    <br>
    <button onclick="checkURL()">Check Safety</button>

    <div id="result" class="result"></div>
  </div>

  <footer>
    🚀 HackVerse Team Nexus
  </footer>

  <script>
    async function checkURL() {
      const url = document.getElementById("urlInput").value;
      const resultBox = document.getElementById("result");

      if (!url) {
        resultBox.style.display = "block";
        resultBox.className = "result suspicious";
        resultBox.textContent = "❌ Please enter a URL!";
        return;
      }

      try {
        const response = await fetch(`https://YOUR-LAMBDA-URL.execute-api.REGION.amazonaws.com/?url=${encodeURIComponent(url)}`);
        const data = await response.json();

        resultBox.style.display = "block";
        if (data.status === "legit") {
          resultBox.className = "result legit";
          resultBox.textContent = data.message;
        } else {
          resultBox.className = "result suspicious";
          resultBox.textContent = data.message;
        }
      } catch (error) {
        resultBox.style.display = "block";
        resultBox.className = "result suspicious";
        resultBox.textContent = "⚠️ Server error. Try again.";
      }
    }
  </script>
</body>
</html>

