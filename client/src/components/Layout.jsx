import React from 'react'
import { Outlet, Link, useLocation } from 'react-router-dom'

export default function Layout({ user, onLogout }) {
  const location = useLocation()
  
  const isActive = (path) => {
    return location.pathname === path ? 'bg-primary text-white' : 'text-gray-700 hover:bg-gray-100'
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <nav className="bg-white shadow-lg">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between h-16">
            <div className="flex">
              <div className="flex-shrink-0 flex items-center">
                <h1 className="text-xl font-bold text-primary">
                  Church Records / திருச்சபை பதிவுகள்
                </h1>
              </div>
              <div className="hidden sm:ml-6 sm:flex sm:space-x-4">
                <Link
                  to="/"
                  className={`${isActive('/')} inline-flex items-center px-3 py-2 rounded-md text-sm font-medium`}
                >
                  Dashboard / முகப்பு
                </Link>
                {(user.role === 'admin' || user.role === 'data_entry') && (
                  <>
                    <Link
                      to="/baptism/new"
                      className={`${isActive('/baptism/new')} inline-flex items-center px-3 py-2 rounded-md text-sm font-medium`}
                    >
                      New Baptism / புதிய ஞானஸ்நானம்
                    </Link>
                    <Link
                      to="/death/new"
                      className={`${isActive('/death/new')} inline-flex items-center px-3 py-2 rounded-md text-sm font-medium`}
                    >
                      New Death / புதிய இறப்பு
                    </Link>
                  </>
                )}
                <Link
                  to="/baptism/list"
                  className={`${isActive('/baptism/list')} inline-flex items-center px-3 py-2 rounded-md text-sm font-medium`}
                >
                  Baptism Records / ஞானஸ்நான பதிவுகள்
                </Link>
                <Link
                  to="/death/list"
                  className={`${isActive('/death/list')} inline-flex items-center px-3 py-2 rounded-md text-sm font-medium`}
                >
                  Death Records / இறப்பு பதிவுகள்
                </Link>
                <Link
                  to="/reports"
                  className={`${isActive('/reports')} inline-flex items-center px-3 py-2 rounded-md text-sm font-medium`}
                >
                  Reports / அறிக்கைகள்
                </Link>
              </div>
            </div>
            <div className="flex items-center">
              <span className="text-sm text-gray-600 mr-4">
                {user.username} ({user.role})
              </span>
              <button
                onClick={onLogout}
                className="btn-secondary"
              >
                Logout / வெளியேறு
              </button>
            </div>
          </div>
        </div>
      </nav>

      <main className="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
        <Outlet />
      </main>
    </div>
  )
}
