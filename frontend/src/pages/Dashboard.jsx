import React, { useState, useEffect } from 'react'
import axios from 'axios'
import { 
  PieChart, Pie, Cell, Tooltip, ResponsiveContainer 
} from 'recharts'
import { 
  Shield, AlertTriangle, MessageSquare, 
  Download, RefreshCw 
} from 'lucide-react'
import ReviewInput from '../components/ReviewInput'

const Dashboard = ({ user }) => {
  const [stats, setStats] = useState(null)
  const [loading, setLoading] = useState(true)

  const fetchStats = async () => {
    setLoading(true)
    try {
      const resp = await axios.get('http://localhost:5000/api/dashboard/stats')
      setStats(resp.data)
    } catch (err) {
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  const handleDownloadReport = async () => {
    try {
      const resp = await axios.get('http://localhost:5000/api/dashboard/report', {
        responseType: 'blob'
      })
      
      const url = window.URL.createObjectURL(new Blob([resp.data]))
      const link = document.createElement('a')
      link.href = url
      link.setAttribute('download', 'analysis_report.pdf')
      document.body.appendChild(link)
      link.click()
      link.remove()
    } catch (err) {
      console.error('Error downloading report:', err)
    }
  }

  useEffect(() => {
    fetchStats()
  }, [])

  return (
    <div className="dashboard-container">
      <header className="dashboard-header">
        <div>
          <h1>Welcome, <span className="accent">{user.username}</span></h1>
          <p className="text-muted">Here's your review analysis overview</p>
        </div>
        <button onClick={fetchStats} className="btn glass">
          <RefreshCw size={18} className={loading ? 'animate-spin' : ''} /> 
          Refresh
        </button>
      </header>
      
      <div className="stats-grid">
        <div className="stat-card glass">
          <div className="stat-icon purple"><MessageSquare size={24} /></div>
          <div>
            <h3>{stats?.total_reviews || 0}</h3>
            <p>Total Reviews</p>
          </div>
        </div>
        <div className="stat-card glass">
          <div className="stat-icon red"><AlertTriangle size={24} /></div>
          <div>
            <h3>{stats?.fake_reviews || 0}</h3>
            <p>Fake Reviews</p>
          </div>
        </div>
        <div className="stat-card glass">
          <div className="stat-icon blue"><Shield size={24} /></div>
          <div>
            <h3>{stats?.avg_authenticity || 0}%</h3>
            <p>Avg Authenticity</p>
          </div>
        </div>
      </div>

      <div className="dashboard-main-grid">
        <div className="input-section">
          <ReviewInput onAnalysisComplete={fetchStats} />
        </div>
        
        <div className="charts-section glass">
          <h3>Sentiment Distribution</h3>
          <div className="chart-container">
            {stats && stats.total_reviews > 0 ? (
              <ResponsiveContainer width="100%" height={250}>
                <PieChart>
                  <Pie
                    data={[
                      { name: 'Positive', value: stats.sentiment_counts.positive },
                      { name: 'Negative', value: stats.sentiment_counts.negative },
                      { name: 'Neutral', value: stats.sentiment_counts.neutral }
                    ]}
                    cx="50%"
                    cy="50%"
                    innerRadius={60}
                    outerRadius={80}
                    paddingAngle={5}
                    dataKey="value"
                  >
                    <Cell fill="#22c55e" />
                    <Cell fill="#ef4444" />
                    <Cell fill="#94a3b8" />
                  </Pie>
                  <Tooltip 
                    contentStyle={{ backgroundColor: '#1e293b', border: '1px solid rgba(255,255,255,0.1)' }}
                    itemStyle={{ color: '#fff' }}
                  />
                </PieChart>
              </ResponsiveContainer>
            ) : (
                <div className="no-data">No data available</div>
            )}
          </div>
          <div className="chart-legend">
            <span className="legend-item"><span className="dot pos"></span> Positive</span>
            <span className="legend-item"><span className="dot neg"></span> Negative</span>
            <span className="legend-item"><span className="dot neu"></span> Neutral</span>
          </div>
        </div>
      </div>

      <div className="history-section">
        <div className="section-header">
          <h3>Recent Analysis History</h3>
          <button onClick={handleDownloadReport} className="btn btn-primary" disabled={!stats?.total_reviews}>
            <Download size={18} /> Download Report
          </button>
        </div>
        
        <div className="history-list glass">
          {stats?.history.length > 0 ? (
            stats.history.map(item => (
              <div key={item.id} className="history-item">
                <div className="item-content">
                  <p className="review-text">{item.content}</p>
                  {item.patterns?.length > 0 && (
                    <div className="patterns">
                      {item.patterns.map((p, i) => (
                        <span key={i} className="pattern-tag">{p}</span>
                      ))}
                    </div>
                  )}
                </div>
                <div className="item-meta">
                  <div className="meta-results">
                    <span className={`badge badge-${item.classification}`}>{item.classification}</span>
                    <span className="score-badge">{item.authenticity_score}% Authentic</span>
                    <span className={`sentiment-badge ${item.sentiment}`}>{item.sentiment}</span>
                  </div>
                  <span className="date">{new Date(item.date).toLocaleDateString()}</span>
                </div>
              </div>
            ))
          ) : (
            <div className="empty-history">No analysis history found. Start by analyzing a review!</div>
          )}
        </div>
      </div>
    </div>
  )
}

export default Dashboard
