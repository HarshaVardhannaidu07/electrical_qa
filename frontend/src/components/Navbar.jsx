import { Link, useNavigate } from 'react-router-dom';
import { LayoutDashboard, Plus, LogOut } from 'lucide-react';
import { isAuthenticated, logout } from '../services/api';

function Navbar() {
  const navigate = useNavigate();
  const isAuth = isAuthenticated();

  const handleLogout = () => {
    logout();
    navigate('/login');
  };

  return (
    <nav className="navbar">
      <Link to="/" className="navbar-brand">
        Electrical Q&A
      </Link>
      <div className="navbar-menu">
        {isAuth ? (
          <>
            <Link to="/dashboard" className="nav-link">
              <LayoutDashboard size={16} />
              Dashboard
            </Link>
            <Link to="/ask" className="nav-link">
              <Plus size={16} />
              Ask
            </Link>
            <button onClick={handleLogout} className="btn-logout">
              <LogOut size={16} />
              Logout
            </button>
          </>
        ) : (
          <>
            <Link to="/login" className="nav-link">
              Login
            </Link>
            <Link to="/register" className="nav-link">
              Register
            </Link>
          </>
        )}
      </div>
    </nav>
  );
}

export default Navbar;
