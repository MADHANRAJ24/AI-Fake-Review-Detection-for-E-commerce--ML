import React from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { ShieldCheck, LayoutDashboard, User as UserIcon, Info } from 'lucide-react'

const Navbar = ({ user }) => {

  return (
    <nav className="navbar glass">
      <div className="nav-container">
        <Link to="/" className="nav-logo">
          <ShieldCheck className="logo-icon" size={32} />
          <span className="logo-text">Guard<span className="accent">AI</span></span>
        </Link>
        
        <div className="nav-menu">
          <div className="nav-links">
            <Link to="/" className="nav-link">
              <LayoutDashboard size={20} />
              <span>Dashboard</span>
            </Link>
            <Link to="/about" className="nav-link">
              <Info size={20} />
              <span>About</span>
            </Link>
            <div className="user-profile">
              <UserIcon size={20} className="user-icon" />
              <span className="username">{user.username}</span>
            </div>
          </div>
        </div>
      </div>
    </nav>
  )
}

export default Navbar
