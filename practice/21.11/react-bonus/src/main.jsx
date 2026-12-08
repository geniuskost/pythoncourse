import { StrictMode, useEffect, useState } from 'react'
import { createRoot } from 'react-dom/client'
import './style.css'

function App() {
  const [books, setBooks] = useState([])
  const [error, setError] = useState('')

  useEffect(() => {
    fetch('http://127.0.0.1:8000/api/books/')
      .then((response) => {
        if (!response.ok) throw new Error(`HTTP ${response.status}`)
        return response.json()
      })
      .then(setBooks)
      .catch((reason) => setError(reason.message))
  }, [])

  return (
    <main>
      <h1>Книги з Django-сервера</h1>
      {error && <p>Помилка: {error}</p>}
      <ul>
        {books.map((book) => (
          <li key={book.id}>
            <b>{book.title}</b>
            <span>{book.author}</span>
            <em>{book.price} грн</em>
          </li>
        ))}
      </ul>
    </main>
  )
}

createRoot(document.getElementById('root')).render(
  <StrictMode>
    <App />
  </StrictMode>,
)
