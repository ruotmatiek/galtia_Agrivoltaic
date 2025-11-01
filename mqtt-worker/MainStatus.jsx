import React from 'react'

function MainStatus({ systemStatus }) {
  if (!systemStatus) {
    return (
      <div className="bg-white rounded-xl shadow-lg p-6">
        <div className="text-center text-gray-500">Loading system status...</div>
      </div>
    )
  }

  const {
    solar_energy_today,
    battery_soc,
    soil_moisture,
    temperature,
    humidity,
    irrigation_status,
    last_updated
  } = systemStatus

  return (
    <div className="dashboard-grid">
      {/* Solar Energy Card */}
      <div className="status-card solar">
        <div className="flex items-center justify-between">
          <div>
            <h3 className="text-lg font-semibold text-gray-700">Solar Energy Today</h3>
            <p className="text-3xl font-bold text-galtia-orange mt-2">
              {solar_energy_today} kWh
            </p>
          </div>
          <div className="text-4xl">☀️</div>
        </div>
        <div className="mt-4">
          <div className="w-full bg-gray-200 rounded-full h-2">
            <div 
              className="bg-galtia-orange h-2 rounded-full" 
              style={{ width: `${Math.min(solar_energy_today / 10 * 100, 100)}%` }}
            ></div>
          </div>
          <p className="text-sm text-gray-500 mt-1">Energy generation</p>
        </div>
      </div>

      {/* Battery Status Card */}
      <div className="status-card battery">
        <div className="flex items-center justify-between">
          <div>
            <h3 className="text-lg font-semibold text-gray-700">Battery Status</h3>
            <p className="text-3xl font-bold text-galtia-green mt-2">
              {battery_soc}%
            </p>
          </div>
          <div className="text-4xl">🔋</div>
        </div>
        <div className="mt-4">
          <div className="w-full bg-gray-200 rounded-full h-2">
            <div 
              className="bg-galtia-green h-2 rounded-full" 
              style={{ width: `${battery_soc}%` }}
            ></div>
          </div>
          <p className="text-sm text-gray-500 mt-1">State of Charge</p>
        </div>
      </div>

      {/* Soil Moisture Card */}
      <div className="status-card soil">
        <div className="flex items-center justify-between">
          <div>
            <h3 className="text-lg font-semibold text-gray-700">Soil Moisture</h3>
            <p className="text-3xl font-bold text-blue-600 mt-2">
              {soil_moisture} m³/m³
            </p>
          </div>
          <div className="text-4xl">🌱</div>
        </div>
        <div className="mt-4">
          <div className="w-full bg-gray-200 rounded-full h-2">
            <div 
              className="bg-blue-500 h-2 rounded-full" 
              style={{ width: `${soil_moisture * 100}%` }}
            ></div>
          </div>
          <p className="text-sm text-gray-500 mt-1">
            Irrigation: <span className={irrigation_status ? "text-green-600 font-medium" : "text-red-600 font-medium"}>
              {irrigation_status ? "ACTIVE" : "INACTIVE"}
            </span>
          </p>
        </div>
      </div>

      {/* Weather Conditions Card */}
      <div className="status-card weather">
        <div className="flex items-center justify-between">
          <div>
            <h3 className="text-lg font-semibold text-gray-700">Weather Conditions</h3>
            <div className="flex space-x-4 mt-2">
              <div>
                <p className="text-2xl font-bold text-purple-600">{temperature}°C</p>
                <p className="text-sm text-gray-500">Temperature</p>
              </div>
              <div>
                <p className="text-2xl font-bold text-cyan-600">{humidity}%</p>
                <p className="text-sm text-gray-500">Humidity</p>
              </div>
            </div>
          </div>
          <div className="text-4xl">🌡️</div>
        </div>
        <div className="mt-4 text-xs text-gray-500">
          Last updated: {new Date(last_updated).toLocaleTimeString()}
        </div>
      </div>
    </div>
  )
}

export default MainStatus