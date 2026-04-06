import React, { useState } from 'react'
import axios from 'axios'
import { Upload, Send, Loader2, CheckCircle, AlertCircle } from 'lucide-react'

const ReviewInput = ({ onAnalysisComplete }) => {
  const [text, setText] = useState('')
  const [file, setFile] = useState(null)
  const [loading, setLoading] = useState(false)
  const [status, setStatus] = useState(null) // null, 'success', 'error'

  const handleTextSubmit = async (e) => {
    e.preventDefault()
    if (!text.trim()) return
    
    setLoading(true)
    setStatus(null)
    try {
      await axios.post('http://localhost:5000/api/analyze', { text })
      setText('')
      setStatus('success')
      setTimeout(() => setStatus(null), 3000)
      onAnalysisComplete()
    } catch (err) {
      console.error(err)
      setStatus('error')
    } finally {
      setLoading(false)
    }
  }

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0]
    setFile(selectedFile)
    if (selectedFile) {
        // Automatically trigger upload for UX
        handleFileUpload(selectedFile)
    }
  }

  const handleFileUpload = async (selectedFile) => {
    setLoading(true)
    const formData = new FormData()
    formData.append('file', selectedFile)
    
    try {
      await axios.post('http://localhost:5000/api/analyze/csv', formData, {
        headers: { 
          'Content-Type': 'multipart/form-data'
        }
      })
      setFile(null)
      setStatus('success')
      setTimeout(() => setStatus(null), 3000)
      onAnalysisComplete()
    } catch (err) {
      console.error(err)
      setStatus('error')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="review-input-card glass">
      <div className="input-header">
        <h3>New Analysis</h3>
        <p className="text-muted">Analyze single text or bulk via CSV</p>
      </div>
      
      <div className="input-content">
        <form onSubmit={handleTextSubmit}>
          <textarea 
            className="input-field review-textarea" 
            placeholder="Paste a product review here to check for authenticity..."
            value={text}
            onChange={(e) => setText(e.target.value)}
            rows={6}
          ></textarea>
          
          <div className="input-footer">
            <div className="upload-section">
              <label className="file-upload-btn">
                <Upload size={18} />
                <span>Bulk Upload (CSV)</span>
                <input 
                  type="file" 
                  onChange={handleFileChange} 
                  accept=".csv" 
                  style={{ display: 'none' }}
                />
              </label>
              {file && <span className="file-name">{file.name}</span>}
            </div>
            
            <button 
              type="submit" 
              className={`btn btn-primary ${status === 'success' ? 'btn-success' : ''}`} 
              disabled={loading || !text.trim()}
            >
              {loading ? (
                <Loader2 className="animate-spin" />
              ) : status === 'success' ? (
                <CheckCircle size={20} />
              ) : status === 'error' ? (
                <AlertCircle size={20} />
              ) : (
                <Send size={18} />
              )}
              {status === 'success' ? 'Analyzed!' : 'Analyze Review'}
            </button>
          </div>
        </form>
      </div>
    </div>
  )
}

export default ReviewInput
