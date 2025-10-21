import React, { useState, useEffect } from 'react'
import axios from 'axios'
import { Link } from 'react-router-dom'

export default function Dashboard({ user }) {
  const [stats, setStats] = useState({
    baptismCount: 0,
    deathCount: 0
  })

  useEffect(() => {
    fetchStats()
  }, [])

  const fetchStats = async () => {
    try {
      const [baptismRes, deathRes] = await Promise.all([
        axios.get('/api/baptism?per_page=1'),
        axios.get('/api/death?per_page=1')
      ])
      setStats({
        baptismCount: baptismRes.data.total || 0,
        deathCount: deathRes.data.total || 0
      })
    } catch (error) {
      console.error('Error fetching stats:', error)
    }
  }

  return (
    <div className="px-4 sm:px-0">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900">
          Dashboard / முகப்பு
        </h1>
        <p className="text-gray-600 mt-2">
          Welcome, {user.username} | Role: {user.role}
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        <div className="card bg-gradient-to-br from-blue-500 to-blue-600 text-white">
          <h3 className="text-lg font-semibold mb-2">
            Baptism Records / ஞானஸ்நான பதிவுகள்
          </h3>
          <p className="text-4xl font-bold">{stats.baptismCount}</p>
          <Link 
            to="/baptism/list" 
            className="mt-4 inline-block text-sm hover:underline"
          >
            View All →
          </Link>
        </div>

        <div className="card bg-gradient-to-br from-purple-500 to-purple-600 text-white">
          <h3 className="text-lg font-semibold mb-2">
            Death Records / இறப்பு பதிவுகள்
          </h3>
          <p className="text-4xl font-bold">{stats.deathCount}</p>
          <Link 
            to="/death/list" 
            className="mt-4 inline-block text-sm hover:underline"
          >
            View All →
          </Link>
        </div>

        {(user.role === 'admin' || user.role === 'data_entry') && (
          <div className="card bg-gradient-to-br from-green-500 to-green-600 text-white">
            <h3 className="text-lg font-semibold mb-2">
              Quick Actions / விரைவு செயல்கள்
            </h3>
            <div className="space-y-2 mt-4">
              <Link 
                to="/baptism/new" 
                className="block bg-white text-green-600 px-4 py-2 rounded hover:bg-gray-100 text-center"
              >
                + New Baptism
              </Link>
              <Link 
                to="/death/new" 
                className="block bg-white text-green-600 px-4 py-2 rounded hover:bg-gray-100 text-center"
              >
                + New Death
              </Link>
            </div>
          </div>
        )}
      </div>

      <div className="mt-8 card">
        <h2 className="text-xl font-bold mb-4">
          System Information / அமைப்பு தகவல்
        </h2>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-sm">
          <div>
            <span className="font-semibold">User Role:</span> {user.role}
          </div>
          <div>
            <span className="font-semibold">Access Level:</span>{' '}
            {user.role === 'admin' 
              ? 'Full Access (Create, Edit, Delete, View)'
              : user.role === 'data_entry'
              ? 'Create & View'
              : 'View Only'
            }
          </div>
        </div>
      </div>
    </div>
  )
}
