import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { AuthProvider, useAuth } from './contexts/AuthContext';
import VideoGenerator from './components/VideoGenerator';
import LandingPage from './components/LandingPage';
import Login from './pages/Login';
import Library from './pages/Library';
import Header from './components/Header';

const PrivateRoute = ({ children }) => {
    const { currentUser, loading } = useAuth();
    // While checking auth status, maybe show nothing or a spinner
    // But since AuthContext has loading state, we can trust currentUser here if not loading?
    // Actually AuthProvider handles rendering children only after loading is false.
    return currentUser ? children : <Navigate to="/login" />;
};

const PublicRoute = ({ children }) => {
    const { currentUser } = useAuth();
    // If logged in, go to the App (Create page), not the Landing Page
    return currentUser ? <Navigate to="/create" /> : children;
};

const AppRoutes = () => {
    return (
        <div className="app-container">
            {/* Header is ONLY shown for protected routes within the app, not Landing/Login? 
                Actually User probably wants Header inside the App. 
                Let's conditionally show Header only if authenticated or on specific routes?
                For now, let's keep Header global but it returns null if not logged in.
                Wait, LandingPage has its own header. We don't want double headers.
            */}
            <Header />
            <Routes>
                {/* Public Landing Page */}
                <Route path="/" element={
                    <PublicRoute>
                        <LandingPage onStart={() => window.location.href = '/login'} />
                    </PublicRoute>
                } />

                {/* Login Page */}
                <Route path="/login" element={
                    <PublicRoute>
                        <Login />
                    </PublicRoute>
                } />

                {/* Protected App Routes */}
                <Route path="/create" element={
                    <PrivateRoute>
                        <VideoGenerator />
                    </PrivateRoute>
                } />
                <Route path="/library" element={
                    <PrivateRoute>
                        <Library />
                    </PrivateRoute>
                } />

                {/* Fallback: If logged in, go to create. If not, go to landing. */}
                <Route path="*" element={<Navigate to="/" replace />} />
            </Routes>
        </div>
    );
};

const App = () => {
    return (
        <Router>
            <AuthProvider>
                <AppRoutes />
            </AuthProvider>
        </Router>
    );
};

export default App;