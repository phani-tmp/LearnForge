import React from 'react';
import { ArrowRight, Play } from 'lucide-react';

import { useNavigate } from 'react-router-dom';
const LandingPage = ({ onStart }) => { // onStart prop is deprecated but kept for compat
    const navigate = useNavigate();
    const handleStart = () => navigate('/login');

    return (
        <div className="landing-page">
            {/* Header */}
            <header className="landing-header">
                <div className="logo">LearnForge</div>
                <nav className="landing-nav">
                    <a href="#">Product</a>
                    <a href="#">Use Cases</a>
                    <a href="#">Pricing</a>
                    <a href="#">Docs</a>
                </nav>
                <button className="btn btn-primary" onClick={handleStart}>Get Started</button>
            </header>

            {/* Hero Section */}
            <main className="landing-hero">
                <div className="hero-content">
                    <h1>Build learning videos <br /> that actually teach.</h1>
                    <p className="hero-subhead">
                        LearnForge is an AI-powered learning studio that generates pedagogically structured animated videos— designed for deep understanding, not just visuals.
                    </p>
                    <div className="hero-actions">
                        <button className="btn btn-primary" onClick={handleStart}>Start building</button>
                        <button className="btn btn-outline" style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                            <Play size={16} fill="currentColor" /> Watch demo <span style={{ color: '#666', fontWeight: 'normal', fontSize: '0.9em' }}>(2 min)</span>
                        </button>
                    </div>
                    <p className="hero-trust">Built for educators, EdTech teams, and training organizations.</p>
                </div>

                <div className="hero-visual">
                    <div className="diagram-card">
                        <div className="diagram-header">Concepts</div>
                        <div className="diagram-graph">
                            {/* Simple S-curve graph simulation with SVG */}
                            <svg viewBox="0 0 200 100" className="graph-svg">
                                <path
                                    d="M 10 90 Q 60 40, 100 60 T 190 20"
                                    fill="none"
                                    stroke="#3b82f6"
                                    strokeWidth="4"
                                    strokeLinecap="round"
                                />
                                <defs>
                                    <marker id="arrow" markerWidth="10" markerHeight="10" refX="0" refY="3" orient="auto" markerUnits="strokeWidth">
                                        <path d="M0,0 L0,6 L9,3 z" fill="#3b82f6" />
                                    </marker>
                                </defs>
                                {/* Arrow head manually placed for simplicity or use marker */}
                                <path d="M 185 25 L 190 20 L 180 18" fill="none" stroke="#3b82f6" strokeWidth="4" strokeLinecap="round" strokeLinejoin="round" />
                            </svg>
                            <div className="graph-area-fill"></div>
                        </div>
                    </div>

                    <div className="diagram-arrow">↓</div>

                    <div className="diagram-card bottom-card">
                        Pedagogical Structure
                    </div>
                </div>
            </main>
        </div>
    );
};

export default LandingPage;
