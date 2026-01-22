import React from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../contexts/AuthContext';

const Header = () => {
    const { currentUser, logout } = useAuth();
    const navigate = useNavigate();

    const handleLogout = async () => {
        await logout();
        navigate('/login');
    };

    if (!currentUser) return null;

    return (
        <nav style={{
            display: 'flex',
            justifyContent: 'space-between',
            alignItems: 'center',
            padding: '1rem 2rem',
            borderBottom: '1px solid var(--border-color)',
            background: 'var(--card-bg)',
            position: 'sticky',
            top: 0,
            zIndex: 100
        }}>
            <Link to="/" style={{ textDecoration: 'none', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                <h1 style={{ fontSize: '1.2rem', fontWeight: 'bold', color: 'var(--text-primary)', margin: 0 }}>
                    LearnForge
                </h1>
                <span style={{
                    background: 'var(--primary)',
                    color: 'white',
                    fontSize: '0.7rem',
                    padding: '0.1rem 0.4rem',
                    borderRadius: '4px',
                    fontWeight: 'bold'
                }}>PRO</span>
            </Link>

            <div style={{ display: 'flex', gap: '2rem', alignItems: 'center' }}>
                <Link to="/" style={{ color: 'var(--text-primary)', textDecoration: 'none', fontWeight: 500 }}>Create</Link>
                <Link to="/library" style={{ color: 'var(--text-primary)', textDecoration: 'none', fontWeight: 500 }}>Library</Link>

                <div style={{ width: '1px', height: '20px', background: 'var(--border-color)' }}></div>

                <div style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
                    {currentUser.photoURL && (
                        <img
                            src={currentUser.photoURL}
                            alt="Profile"
                            style={{ width: 32, height: 32, borderRadius: '50%', border: '2px solid var(--border-color)' }}
                        />
                    )}
                    <button
                        onClick={handleLogout}
                        style={{
                            background: 'transparent',
                            border: 'none',
                            color: 'var(--text-secondary)',
                            fontWeight: 500,
                            cursor: 'pointer',
                            fontSize: '0.9rem'
                        }}
                    >
                        Sign Out
                    </button>
                </div>
            </div>
        </nav>
    );
};

export default Header;
