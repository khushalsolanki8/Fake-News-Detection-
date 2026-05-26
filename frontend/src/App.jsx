import { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [news, setNews] = useState("");
  const [result, setResult] = useState("");
  const [confidence, setConfidence] = useState(0);
  const [loading, setLoading] = useState(false);
  const [darkMode, setDarkMode] = useState(false);
  const [history, setHistory] = useState([]);

  const checkNews = async () => {
    if (!news.trim()) {
      alert("Please enter news text");
      return;
    }

    try {
      setLoading(true);

      const response = await axios.post(
        "http://127.0.0.1:5000/predict",
        { text: news }
      );

      const prediction = response.data.prediction;
      const realProb = response.data.real_probability * 100;

      setResult(prediction);
      setConfidence(realProb.toFixed(0));

      setHistory([
        { text: news, result: prediction },
        ...history
      ]);

    } catch (error) {
      setResult("Server Error");
    } finally {
      setLoading(false);
    }
  };

  const clearAll = () => {
    setNews("");
    setResult("");
    setConfidence(0);
  };

  const loadExample = () => {
    setNews(
      "The World Health Organization reported that vaccination programs help prevent infectious diseases."
    );
  };

  const toggleDarkMode = () => {
    setDarkMode(!darkMode);
  };

  return (
    <div className={darkMode ? "app dark" : "app"}>

      <div className="card">

        <div className="header">
          <h1>📰 Fake News Detection</h1>
          <button onClick={toggleDarkMode} className="dark-btn">
            {darkMode ? "☀ Light" : "🌙 Dark"}
          </button>
        </div>

        <textarea
          placeholder="Paste news text here..."
          value={news}
          onChange={(e) => setNews(e.target.value)}
        />

        <div className="button-group">
          <button onClick={checkNews}>
            {loading ? "Checking..." : "Check News"}
          </button>

          <button onClick={clearAll} className="clear-btn">
            Clear
          </button>

          <button onClick={loadExample} className="example-btn">
            Example
          </button>
        </div>

        {result && (
          <div className="result-section">

            <div
              className={
                result === "REAL NEWS"
                  ? "result real"
                  : "result fake"
              }
            >
              {result}
            </div>

            <div className="confidence">
              Confidence: {confidence}%
            </div>

            <div className="progress-bar">
              <div
                className="progress-fill"
                style={{ width: `${confidence}%` }}
              ></div>
            </div>

          </div>
        )}

      </div>

      <div className="history">
        <h3>History</h3>
        {history.map((item, index) => (
          <div key={index} className="history-item">
            <span>{item.result}</span>
          </div>
        ))}
      </div>

    </div>
  );
}

export default App;
