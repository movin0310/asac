import React, { useState, useEffect } from 'react'
import axios from 'axios'
import { useNavigate } from 'react-router-dom'
import TamilKeyboard from '../components/TamilKeyboard'

export default function DeathForm({ user }) {
  const navigate = useNavigate()
  const [dioceses, setDioceses] = useState([])
  const [loading, setLoading] = useState(false)
  const [activeKeyboard, setActiveKeyboard] = useState(null)
  const [formData, setFormData] = useState({
    deceased_name: '',
    deceased_name_tamil: '',
    death_date: '',
    father_name: '',
    father_name_tamil: '',
    mother_name: '',
    mother_name_tamil: '',
    street_address: '',
    street_address_tamil: '',
    parish: '',
    parish_tamil: '',
    village_name: '',
    village_name_tamil: '',
    diocese: '',
    priest_name: '',
    priest_name_tamil: '',
    phone_number: '',
    email: '',
    anbiam_name: '',
    anbiam_name_tamil: '',
    family_name: '',
    family_name_tamil: '',
    family_card_number: ''
  })

  useEffect(() => {
    fetchDioceses()
  }, [])

  const fetchDioceses = async () => {
    try {
      const response = await axios.get('/api/dioceses')
      setDioceses(response.data)
    } catch (error) {
      console.error('Error fetching dioceses:', error)
    }
  }

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    })
  }

  const handleKeyboardInput = (input) => {
    if (activeKeyboard) {
      setFormData({
        ...formData,
        [activeKeyboard]: input
      })
    }
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setLoading(true)

    try {
      await axios.post('/api/death', formData)
      alert('Death record created successfully!')
      navigate('/death/list')
    } catch (error) {
      console.error('Error creating record:', error)
      alert('Error creating record. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  const FormField = ({ label, labelTamil, name, nameTamil, type = 'text', required = false }) => (
    <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
      <div>
        <label className="label-text">{label} {required && '*'}</label>
        <input
          type={type}
          name={name}
          value={formData[name]}
          onChange={handleChange}
          className="input-field"
          required={required}
        />
      </div>
      {nameTamil && (
        <div>
          <label className="label-text">{labelTamil}</label>
          <input
            type="text"
            name={nameTamil}
            value={formData[nameTamil]}
            onChange={handleChange}
            onFocus={() => setActiveKeyboard(nameTamil)}
            className="input-field tamil-text"
          />
          {activeKeyboard === nameTamil && (
            <TamilKeyboard onKeyPress={handleKeyboardInput} inputName={nameTamil} />
          )}
        </div>
      )}
    </div>
  )

  return (
    <div className="px-4 sm:px-0">
      <div className="mb-6">
        <h1 className="text-3xl font-bold text-gray-900">
          New Death Record / புதிய இறப்பு பதிவு
        </h1>
      </div>

      <form onSubmit={handleSubmit} className="card space-y-6">
        <FormField
          label="Deceased Name"
          labelTamil="இறந்தவர் பெயர்"
          name="deceased_name"
          nameTamil="deceased_name_tamil"
          required
        />

        <div>
          <label className="label-text">Death Date / இறப்பு தேதி *</label>
          <input
            type="date"
            name="death_date"
            value={formData.death_date}
            onChange={handleChange}
            className="input-field"
            required
          />
        </div>

        <FormField
          label="Father Name"
          labelTamil="தந்தை பெயர்"
          name="father_name"
          nameTamil="father_name_tamil"
        />

        <FormField
          label="Mother Name"
          labelTamil="தாய் பெயர்"
          name="mother_name"
          nameTamil="mother_name_tamil"
        />

        <FormField
          label="Street Address"
          labelTamil="தெரு முகவரி"
          name="street_address"
          nameTamil="street_address_tamil"
          required
        />

        <FormField
          label="Parish"
          labelTamil="திருச்சபை"
          name="parish"
          nameTamil="parish_tamil"
          required
        />

        <FormField
          label="Village Name"
          labelTamil="கிராம பெயர்"
          name="village_name"
          nameTamil="village_name_tamil"
          required
        />

        <div>
          <label className="label-text">Diocese / மறைமாவட்டம் *</label>
          <select
            name="diocese"
            value={formData.diocese}
            onChange={handleChange}
            className="input-field"
            required
          >
            <option value="">Select Diocese / மறைமாவட்டத்தைத் தேர்ந்தெடுக்கவும்</option>
            {dioceses.map(diocese => (
              <option key={diocese} value={diocese}>{diocese}</option>
            ))}
          </select>
        </div>

        <FormField
          label="Priest Name"
          labelTamil="குரு பெயர்"
          name="priest_name"
          nameTamil="priest_name_tamil"
          required
        />

        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <label className="label-text">Phone Number / தொலைபேசி எண்</label>
            <input
              type="tel"
              name="phone_number"
              value={formData.phone_number}
              onChange={handleChange}
              className="input-field"
            />
          </div>
          <div>
            <label className="label-text">Email / மின்னஞ்சல்</label>
            <input
              type="email"
              name="email"
              value={formData.email}
              onChange={handleChange}
              className="input-field"
            />
          </div>
        </div>

        <FormField
          label="Anbiam Name"
          labelTamil="அன்பியம் பெயர்"
          name="anbiam_name"
          nameTamil="anbiam_name_tamil"
        />

        <FormField
          label="Family Name"
          labelTamil="குடும்ப பெயர்"
          name="family_name"
          nameTamil="family_name_tamil"
        />

        <div>
          <label className="label-text">Family Card Number / குடும்ப அட்டை எண்</label>
          <input
            type="text"
            name="family_card_number"
            value={formData.family_card_number}
            onChange={handleChange}
            className="input-field"
          />
        </div>

        <div className="flex gap-4">
          <button
            type="submit"
            disabled={loading}
            className="btn-primary"
          >
            {loading ? 'Saving...' : 'Save Record / பதிவு சேமி'}
          </button>
          <button
            type="button"
            onClick={() => navigate('/death/list')}
            className="btn-secondary"
          >
            Cancel / ரத்து செய்
          </button>
        </div>
      </form>
    </div>
  )
}
