import React from 'react'
import { Info, Shield, Zap, Target } from 'lucide-react'
import { motion } from 'framer-motion'

const About = () => {
  return (
    <motion.div 
      className="about-container"
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5 }}
    >
      <div className="about-hero glass">
        <Shield size={64} className="accent" />
        <h1>About <span className="accent">GuardAI</span></h1>
        <p>Your Trusted Shield Against Fake E-commerce Reviews</p>
      </div>

      <div className="about-grid">
        <section className="about-card glass">
          <div className="card-header">
            <Target className="accent" />
            <h2>Mission</h2>
          </div>
          <p>
            In a world of automated bots and paid review farms, GuardAI aims to restore 
            trust in online shopping. Our mission is to provide businesses and consumers 
            with real-time, AI-driven authenticity verification.
          </p>
        </section>

        <section className="about-card glass">
          <div className="card-header">
            <Zap className="accent" />
            <h2>How it works</h2>
          </div>
          <p>
            We use two primary deep learning models hosted on Hugging Face:
          </p>
          <ul>
            <li><strong>Fake Detector:</strong> Analyzes linguistic patterns and structure to distinguish between human and computer-generated text.</li>
            <li><strong>Sentiment Analyzer:</strong> Leverages DistilBERT to classify the emotional tone of the review.</li>
          </ul>
        </section>

        <section className="about-card glass">
          <div className="card-header">
            <Info className="accent" />
            <h2>Features</h2>
          </div>
          <ul>
            <li>Real-time single review scoring</li>
            <li>Bulk processing (CSV upload)</li>
            <li>Pattern-based suspicion detection</li>
            <li>Comprehensive PDF reporting</li>
          </ul>
        </section>
      </div>

      <div className="tech-stack glass">
        <h2>Tech Stack</h2>
        <div className="tech-badges">
          <span className="badge">React 19</span>
          <span className="badge">Flask</span>
          <span className="badge">Transformers</span>
          <span className="badge">SQLite</span>
          <span className="badge">Recharts</span>
        </div>
      </div>
    </motion.div>
  )
}

export default About
