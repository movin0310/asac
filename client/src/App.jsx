import React, { useState, useEffect } from 'react'
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom'
import axios from 'axios'
import Login from './pages/Login'
import Dashboard from './pages/Dashboard'
import BaptismForm from './pages/BaptismForm'
import DeathForm from './pages/DeathForm'
import BaptismList from './pages/BaptismList'
import DeathList from './pages/DeathList'
import Reports from './pages/Reports'
import Layout from './components/Layout'

axios.defaults.withCredentials = true

function App() {
  const [user, setUser] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    checkAuth()
  }, [])

  const checkAuth = async () => {
    try {
      const response = await axios.get('/api/auth/me')
      setUser(response.data)
    } catch (error) {
      setUser(null)
    } finally {
      setLoading(false)
    }
  }

  const login = async (username, password) => {
    const response = await axios.post('/api/auth/login', { username, password })
    if (response.data.success) {
      setUser(response.data.user)
      return true
    }
    return false
  }

  const logout = async () => {
    await axios.post('/api/auth/logout')
    setUser(null)
  }

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-xl">Loading...</div>
      </div>
    )
  }

  return (
    <BrowserRouter>
      <Routes>
        <Route 
          path="/login" 
          element={!user ? <Login onLogin={login} /> : <Navigate to="/" />} 
        />
        <Route 
          path="/" 
          element={user ? <Layout user={user} onLogout={logout} /> : <Navigate to="/login" />}
        >
          <Route index element={<Dashboard user={user} />} />
          <Route path="baptism/new" element={<BaptismForm user={user} />} />
          <Route path="baptism/list" element={<BaptismList user={user} />} />
          <Route path="death/new" element={<DeathForm user={user} />} />
          <Route path="death/list" element={<DeathList user={user} />} />
          <Route path="reports" element={<Reports user={user} />} />
        </Route>
      </Routes>
    </BrowserRouter>
  )
}

export default App
