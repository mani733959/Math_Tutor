import { useState, useEffect } from 'react'
import './App.css'

function App() {
  const [question, setQuestion] = useState('')
  const [answer, setAnswer] = useState('')
  const [explanation, setExplanation] = useState('')
  const [history, setHistory] = useState([])
  const [showHistory, setShowHistory] = useState(false)
  const [loading, setLoading] = useState(false)

  const API_BASE = 'http://localhost:8000'

  useEffect(() => {
    loadHistory()
  }, [])

  const loadHistory = async () => {
    try {
      const response = await fetch(`${API_BASE}/history`)
      const data = await response.json()
      setHistory(data)
    } catch (error) {
      console.error('Error loading history:', error)
    }
  }

  const solveQuestion = async () => {
    if (!question.trim()) return

    setLoading(true)
    try {
      const response = await fetch(`${API_BASE}/solve`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ question }),
      })
      const data = await response.json()
      setAnswer(data.answer)
      setExplanation(data.explanation)
      setShowHistory(true)
      loadHistory() // Refresh history
    } catch (error) {
      console.error('Error solving question:', error)
      setAnswer('Error solving question')
      setExplanation('')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="app">
      <header>
        <h1>Math Tutor</h1>
      </header>
      <main>
        <div className="solver">
          <h2>Solve Math Problem</h2>
          <textarea
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            placeholder="Enter your math question here..."
            rows={3}
          />
          <button onClick={solveQuestion} disabled={loading}>
            {loading ? 'Solving...' : 'Solve'}
          </button>
          {answer && (
            <div className="result">
              <h3>Answer: {answer}</h3>
              {explanation && <p>Explanation: {explanation}</p>}
            </div>
          )}
        </div>
        {showHistory && history.length > 0 && (
          <div className="history">
            <h2>History</h2>
            <ul>
              {history.map((item, index) => (
                <li key={index}>
                  <strong>Q:</strong> {item.question}<br />
                  <strong>A:</strong> {item.answer}
                </li>
              ))}
            </ul>
          </div>
        )}
      </main>
    </div>
  )
}

export default App
