import React, { useState } from 'react'
import axios from 'axios'

export default function Reports({ user }) {
  const [reportType, setReportType] = useState('monthly_baptism')
  const [params, setParams] = useState({
    month: new Date().getMonth() + 1,
    year: new Date().getFullYear(),
    parish: '',
    familyName: ''
  })
  const [loading, setLoading] = useState(false)

  const handleGenerateReport = async () => {
    setLoading(true)
    try {
      let url = ''
      let filename = ''
      
      if (reportType === 'monthly_baptism') {
        url = `/api/reports/monthly-baptism?month=${params.month}&year=${params.year}`
        filename = `monthly_baptism_${params.month}_${params.year}.pdf`
      } else if (reportType === 'annual_parish') {
        if (!params.parish) {
          alert('Please enter parish name')
          setLoading(false)
          return
        }
        url = `/api/reports/annual-parish?parish=${encodeURIComponent(params.parish)}&year=${params.year}`
        filename = `parish_report_${params.parish}_${params.year}.pdf`
      } else if (reportType === 'family_records') {
        if (!params.familyName) {
          alert('Please enter family name')
          setLoading(false)
          return
        }
        url = `/api/reports/family?family_name=${encodeURIComponent(params.familyName)}`
        filename = `family_report_${params.familyName}.pdf`
      }
      
      const response = await axios.get(url, {
        responseType: 'blob'
      })
      
      const blob = new Blob([response.data], { type: 'application/pdf' })
      const downloadUrl = window.URL.createObjectURL(blob)
      const link = document.createElement('a')
      link.href = downloadUrl
      link.download = filename
      document.body.appendChild(link)
      link.click()
      link.remove()
      window.URL.revokeObjectURL(downloadUrl)
      
      alert('Report downloaded successfully!')
    } catch (error) {
      console.error('Error generating report:', error)
      alert('Error generating report. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="px-4 sm:px-0">
      <div className="mb-6">
        <h1 className="text-3xl font-bold text-gray-900">
          Reports / அறிக்கைகள்
        </h1>
      </div>

      <div className="card space-y-6">
        <div>
          <label className="label-text">Report Type / அறிக்கை வகை</label>
          <select
            value={reportType}
            onChange={(e) => setReportType(e.target.value)}
            className="input-field"
          >
            <option value="monthly_baptism">Monthly Baptism Summary / மாதாந்திர ஞானஸ்நான சுருக்கம்</option>
            <option value="annual_parish">Annual Statistics by Parish / திருச்சபை வாரியாக வருடாந்திர புள்ளிவிவரங்கள்</option>
            <option value="family_records">Family Records Report / குடும்ப பதிவுகள் அறிக்கை</option>
          </select>
        </div>

        {reportType === 'monthly_baptism' && (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <label className="label-text">Month / மாதம்</label>
              <select
                value={params.month}
                onChange={(e) => setParams({ ...params, month: e.target.value })}
                className="input-field"
              >
                {[...Array(12)].map((_, i) => (
                  <option key={i + 1} value={i + 1}>
                    {new Date(2000, i, 1).toLocaleString('default', { month: 'long' })}
                  </option>
                ))}
              </select>
            </div>
            <div>
              <label className="label-text">Year / ஆண்டு</label>
              <input
                type="number"
                value={params.year}
                onChange={(e) => setParams({ ...params, year: e.target.value })}
                className="input-field"
              />
            </div>
          </div>
        )}

        {reportType === 'annual_parish' && (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <label className="label-text">Parish / திருச்சபை</label>
              <input
                type="text"
                value={params.parish}
                onChange={(e) => setParams({ ...params, parish: e.target.value })}
                className="input-field"
                placeholder="Enter parish name"
              />
            </div>
            <div>
              <label className="label-text">Year / ஆண்டு</label>
              <input
                type="number"
                value={params.year}
                onChange={(e) => setParams({ ...params, year: e.target.value })}
                className="input-field"
              />
            </div>
          </div>
        )}

        {reportType === 'family_records' && (
          <div>
            <label className="label-text">Family Name / குடும்ப பெயர்</label>
            <input
              type="text"
              value={params.familyName}
              onChange={(e) => setParams({ ...params, familyName: e.target.value })}
              className="input-field"
              placeholder="Enter family name"
            />
          </div>
        )}

        <div className="flex gap-4">
          <button
            onClick={handleGenerateReport}
            disabled={loading}
            className="btn-primary"
          >
            {loading ? 'Generating...' : 'Generate & Download PDF / PDF பதிவிறக்கு'}
          </button>
        </div>

        <div className="mt-8 p-4 bg-blue-50 rounded-lg">
          <h3 className="font-semibold mb-2">Report Preview / அறிக்கை முன்னோட்டம்</h3>
          <p className="text-sm text-gray-600">
            Report data will be displayed here once generated.
          </p>
        </div>
      </div>
    </div>
  )
}
