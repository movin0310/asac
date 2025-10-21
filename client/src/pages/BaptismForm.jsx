import React, { useState, useEffect } from 'react'
import axios from 'axios'
import { useNavigate } from 'react-router-dom'
import TamilKeyboard from '../components/TamilKeyboard'

export default function BaptismForm({ user }) {
  const navigate = useNavigate()
  const [dioceses, setDioceses] = useState([])
  const [loading, setLoading] = useState(false)
  const [activeKeyboard, setActiveKeyboard] = useState(null)
  const [formData, setFormData] = useState({
    child_name: '',
    child_name_tamil: '',
    date_of_birth: '',
    baptism_date: '',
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
    godfather: '',
    godfather_tamil: '',
    godmother: '',
    godmother_tamil: '',
    phone_number: '',
    email: '',
    anbiam_name: '',
    anbiam_name_tamil: '',
    family_name: '',
    family_name_tamil: '',
    birth_place: '',
    birth_place_tamil: '',
    family_card_number: ''
  })
  const [file, setFile] = useState(null)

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

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0]
    if (selectedFile && selectedFile.size > 5 * 1024 * 1024) {
      alert('File size must be less than 5MB')
      e.target.value = ''
      return
    }
    setFile(selectedFile)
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
      const submitData = new FormData()
      Object.keys(formData).forEach(key => {
        submitData.append(key, formData[key])
      })
      if (file) {
        submitData.append('birth_certificate', file)
      }

      await axios.post('/api/baptism', submitData, {
        headers: {
          'Content-Type': 'multipart/form-data'
        }
      })

      alert('Baptism record created successfully!')
      navigate('/baptism/list')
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
          New Baptism Record / புதிய ஞானஸ்நான பதிவு
        </h1>
      </div>

      <form onSubmit={handleSubmit} className="card space-y-6">
        <FormField
          label="Child Name"
          labelTamil="குழந்தை பெயர்"
          name="child_name"
          nameTamil="child_name_tamil"
          required
        />

        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <label className="label-text">Date of Birth *</label>
            <input
              type="date"
              name="date_of_birth"
              value={formData.date_of_birth}
              onChange={handleChange}
              className="input-field"
              required
            />
          </div>
          <div>
            <label className="label-text">Baptism Date *</label>
            <input
              type="date"
              name="baptism_date"
              value={formData.baptism_date}
              onChange={handleChange}
              className="input-field"
              required
            />
          </div>
        </div>

        <FormField
          label="Father Name"
          labelTamil="தந்தை பெயர்"
          name="father_name"
          nameTamil="father_name_tamil"
          required
        />

        <FormField
          label="Mother Name"
          labelTamil="தாய் பெயர்"
          name="mother_name"
          nameTamil="mother_name_tamil"
          required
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

        <FormField
          label="Godfather"
          labelTamil="பெற்றோர் (ஆண்)"
          name="godfather"
          nameTamil="godfather_tamil"
        />

        <FormField
          label="Godmother"
          labelTamil="பெற்றோர் (பெண்)"
          name="godmother"
          nameTamil="godmother_tamil"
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

        <FormField
          label="Birth Place"
          labelTamil="பிறந்த இடம்"
          name="birth_place"
          nameTamil="birth_place_tamil"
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

        <div>
          <label className="label-text">Birth Certificate (PDF/JPG/PNG, max 5MB)</label>
          <input
            type="file"
            accept=".pdf,.jpg,.jpeg,.png"
            onChange={handleFileChange}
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
            onClick={() => navigate('/baptism/list')}
            className="btn-secondary"
          >
            Cancel / ரத்து செய்
          </button>
        </div>
      </form>
    </div>
  )
}
