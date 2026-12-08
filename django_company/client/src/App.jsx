import { useEffect, useState } from 'react'

const API = 'http://127.0.0.1:8000/api/v1'

export default function App() {
  const [departments, setDepartments] = useState([])
  const [services, setServices] = useState([])
  const [form, setForm] = useState({ name: '', email: '', message: '' })
  const [status, setStatus] = useState('')

  async function getJson(url) {
    const response = await fetch(url)
    if (!response.ok) throw new Error(`HTTP ${response.status}`)
    return response.json()
  }

  useEffect(() => {
    Promise.all([getJson(`${API}/departments/`), getJson(`${API}/services/`)])
      .then(([departmentList, serviceList]) => {
        setDepartments(departmentList)
        setServices(serviceList)
      })
      .catch((error) => setStatus(`Сервер недоступний: ${error.message}`))
  }, [])

  function change(event) {
    setForm({ ...form, [event.target.name]: event.target.value })
  }

  async function send(event) {
    event.preventDefault()
    try {
      const response = await fetch(`${API}/clients/`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(form),
      })
      if (!response.ok) throw new Error(`HTTP ${response.status}`)
      setStatus('Заявку відправлено!')
      setForm({ name: '', email: '', message: '' })
    } catch (error) {
      setStatus(`Помилка: ${error.message}`)
    }
  }

  return (
    <main>
      <h1>Моя компанія — React-клієнт</h1>
      {status && <p className="status">{status}</p>}

      <h2>Відділи ({departments.length})</h2>
      <ul>
        {departments.map((department) => (
          <li key={department.id}>
            <b>{department.name}</b>: {department.description}
          </li>
        ))}
      </ul>

      <h2>Залишити заявку</h2>
      <form onSubmit={send}>
        <input name="name" placeholder="Імʼя" value={form.name} onChange={change} required />
        <input name="email" type="email" placeholder="Email" value={form.email} onChange={change} required />
        <textarea name="message" placeholder="Повідомлення" value={form.message} onChange={change} />
        <button type="submit">Відправити</button>
      </form>

      <h2>Послуги ({services.length})</h2>
      <ul>
        {services.map((service) => (
          <li key={service.id}>
            {service.title} — {Number(service.price)} грн
          </li>
        ))}
      </ul>
    </main>
  )
}
