import React, { useState, useEffect } from 'react'
import MainStatus from '../components/MainStatus'
import axios from 'axios'

const BACKEND_URL = import.meta.env.VITE_BACKEND_URL || 'http://localhost:8000'

function Dashboard() {
  const [systemStatus, setSystemStatus] = useState(null)
  const [recentTelemetry, setRecentTelemetry] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchSystemStatus()
    fetchRecentTelemetry()
    
    // Set up polling for real-time updates
    const interval = setInterval(() => {
      fetchSystemStatus()
      fetchRecentTelemetry()
    }, 5000) // Update every 5 seconds
    
    return () => clearInterval(interval)
  }, [])

  const fetchSystemStatus = async () => {
    try {
      const response = await axios.get(`${BACKEND_URL}/api/v1/system-status`)
      setSystemStatus(response.data)
    } catch (error) {
      console.error('Error fetching system status:', error)
    }
  }

  const fetchRecentTelemetry = async () => {
    try {
      const response = await axios.get(`${BACKEND_URL}/api/v1/telemetry?limit=10`)
      setRecentTelemetry(response.data)
    } catch (error) {
      console.error('Error fetching telemetry:', error)
    } finally {
      setLoading(false)
    }
  }

  if (loading && !systemStatus) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-xl text-gray-600">Loading Galtia Dashboard...</div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-green-50 to-blue-50">
      {/* Header */}
      <header className="bg-white shadow-sm border-b">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center py-4">
            <div className="flex items-center space-x-3">
              <div className="w-10 h-10 bg-gradient-to-r from-green-500 to-blue-500 rounded-lg flex items-center justify-center">
                <span className="text-white font-bold text-lg">G</span>
              </div>
              <div>
                <h1 className="text-2xl font-bold text-gray-900">
                  Galtia Smart Agrivoltaic System
                </h1>
                <p className="text-sm text-gray-600">
                  Sustainable Energy-Powered Agriculture Platform
                </p>
              </div>
            </div>
            <div className="text-right">
              <div className="text-sm text-gray-500">South Sudan 🇸🇸</div>
              <div className="text-xs text-gray-400">Real-time Monitoring</div>
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <MainStatus systemStatus={systemStatus} />
        
        {/* Recent Telemetry Section */}
        <div className="mt-8">
          <h2 className="text-xl font-semibold text-gray-800 mb-4">
            Recent Sensor Readings
          </h2>
          <div className="bg-white rounded-xl shadow-lg overflow-hidden">
            <div className="overflow-x-auto">
              <table className="min-w-full divide-y divide-gray-200">
                <thead className="bg-gray-50">
                  <tr>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                      Sensor
                    </th>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                      Type
                    </th>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                      Value
                    </th>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                      Time
                    </th>
                  </tr>
                </thead>
                <tbody className="bg-white divide-y divide-gray-200">
                  {recentTelemetry.map((reading) => (
                    <tr key={reading.id} className="hover:bg-gray-50">
                      <td className="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">
                        {reading.sensor_id}
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500 capitalize">
                        {reading.type.replace('_', ' ')}
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                        <span className={`px-2 py-1 rounded-full text-xs font-medium ${
                          reading.type === 'soil_moisture' 
                            ? reading.value < 0.3 
                              ? 'bg-red-100 text-red-800'
                              : 'bg-green-100 text-green-800'
                            : reading.type === 'battery_soc'
                            ? reading.value < 20
                              ? 'bg-red-100 text-red-800'
                              : 'bg-green-100 text-green-800'
                            : 'bg-blue-100 text-blue-800'
                        }`}>
                          {reading.value} {
                            reading.type === 'soil_moisture' ? 'm³/m³' :
                            reading.type === 'temperature' ? '°C' :
                            reading.type === 'humidity' ? '%' :
                            reading.type === 'solar_output' ? 'kWh' :
                            reading.type === 'battery_soc' ? '%' : ''
                          }
                        </span>
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                        {new Date(reading.ts).toLocaleTimeString()}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>

        {/* Impact Section */}
        <div className="mt-12 grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          <div className="bg-white rounded-xl shadow-lg p-6 text-center">
            <div className="w-12 h-12 bg-green-100 rounded-full flex items-center justify-center mx-auto mb-3">
              <span className="text-2xl">🌱</span>
            </div>
            <h3 className="font-semibold text-gray-800">Food Security</h3>
            <p className="text-sm text-gray-600 mt-2">Year-round cultivation with smart irrigation</p>
          </div>
          
          <div className="bg-white rounded-xl shadow-lg p-6 text-center">
            <div className="w-12 h-12 bg-blue-100 rounded-full flex items-center justify-center mx-auto mb-3">
              <span className="text-2xl">☀️</span>
            </div>
            <h3 className="font-semibold text-gray-800">Clean Energy</h3>
            <p className="text-sm text-gray-600 mt-2">Solar-powered sustainable farming</p>
          </div>
          
          <div className="bg-white rounded-xl shadow-lg p-6 text-center">
            <div className="w-12 h-12 bg-orange-100 rounded-full flex items-center justify-center mx-auto mb-3">
              <span className="text-2xl">💧</span>
            </div>
            <h3 className="font-semibold text-gray-800">Water Efficiency</h3>
            <p className="text-sm text-gray-600 mt-2">Optimized irrigation using IoT data</p>
          </div>
          
          <div className="bg-white rounded-xl shadow-lg p-6 text-center">
            <div className="w-12 h-12 bg-purple-100 rounded-full flex items-center justify-center mx-auto mb-3">
              <span className="text-2xl">📊</span>
            </div>
            <h3 className="font-semibold text-gray-800">Data Driven</h3>
            <p className="text-sm text-gray-600 mt-2">AI analytics for better yields</p>
          </div>
        </div>
      </main>

      {/* Footer */}
      <footer className="bg-white border-t mt-12">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
          <div className="flex flex-col md:flex-row justify-between items-center">
            <div className="text-sm text-gray-600">
              © 2025 Galtia Synergy Tech. Empowering South Sudan through technology.
            </div>
            <div className="flex space-x-4 mt-4 md:mt-0">
              <span className="text-xs bg-green-100 text-green-800 px-2 py-1 rounded">
                SDG 2: Zero Hunger
              </span>
              <span className="text-xs bg-blue-100 text-blue-800 px-2 py-1 rounded">
                SDG 7: Clean Energy
              </span>
              <span className="text-xs bg-orange-100 text-orange-800 px-2 py-1 rounded">
                SDG 9: Innovation
              </span>
            </div>
          </div>
        </div>
      </footer>
    </div>
  )
}

export default Dashboard