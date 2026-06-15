import { useState, useEffect } from 'react';

function App() {
  const [inputValue, setInputValue] = useState('');
  const [result, setResult] = useState(0);
  const [loading, setLoading] = useState(true);

  const BACKEND_URL = 'http://127.0.0.1:8000/api';

  useEffect(() => {
    fetch(`${BACKEND_URL}/result`)
      .then((res) => res.json())
      .then((data) => {
        setResult(data.result);
        setLoading(false);
      })
      .catch((err) => console.error("Error connecting to backend:", err));
  }, []);

  const handleAdd = async () => {
    const number = parseInt(inputValue);
    if (isNaN(number)) {
      alert("Please specify a valid number");
      return;
    }

    try {
      const response = await fetch(`${BACKEND_URL}/add`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ number: number }),
      });
      
      const data = await response.json();
      setResult(data.result); 
      setInputValue('');    
    } catch (error) {
      console.error("Error syncing sum:", error);
    }
  };

  if (loading) return <div className="container">Loading data engine...</div>;

  return (
    <div className="container">
      <h1>Persistent Calculator</h1>
      <div className="result-display">
        Current Total: <strong>{result}</strong>
      </div>
      <div className="input-group">
        <input
          type="number"
          placeholder="Enter a number"
          value={inputValue}
          onChange={(e) => setInputValue(e.target.value)}
        />
        <button onClick={handleAdd}>Add</button>
      </div>
    </div>
  );
}

export default App;