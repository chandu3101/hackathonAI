import React, { useState } from "react";

function Chatbot() {
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");

  const askQuestion = async () => {
    if (!question.trim()) {
      alert("Please enter a question!");
      return;
    }
    setAnswer("Please wait while server is responding..."); 
    try {
      const response = await fetch("http://localhost:5000/ask", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question }),
      });

      const data = await response.json();
      setAnswer(data.answer);
      setQuestion("");
    } catch (error) {
      setAnswer("Error: Could not connect to backend.");
    }
  };

  return (
    <div style={{ width: "400px", margin: "40px auto", padding: "20px", border: "1px solid #ccc", borderRadius: "8px" }}>
      <h2>Chatbot</h2>
      <div>
        <input
          type="text"
          value={question}
          placeholder="Ask something..."
          onChange={(e) => setQuestion(e.target.value)}
          style={{ width: "75%", padding: "10px" }}
        />
        <button onClick={askQuestion} style={{ padding: "10px 15px", marginLeft: "5px" }}>Send</button>
      </div>
      <textarea
        value={answer}
        readOnly
        placeholder="Answer will appear here..."
        style={{ width: "100%", height: "200px", marginTop: "10px", resize: "none" }}
      />
    </div>
  );
}

export default Chatbot;