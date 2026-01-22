import React, { useState, useEffect } from 'react';
import { Sparkles, Upload } from 'lucide-react';
import * as api from '../services/api';
import ProgressTracker from './ProgressTracker';
import VideoPlayer from './VideoPlayer';
import DraftDashboard from './DraftDashboard';

const VideoGenerator = () => {
    const [topic, setTopic] = useState('');
    const [files, setFiles] = useState([]);
    const [jobId, setJobId] = useState(null);
    const [status, setStatus] = useState(null);
    const [progress, setProgress] = useState('');
    const [videoUrl, setVideoUrl] = useState(null);
    const [loading, setLoading] = useState(false);
    const [draftReady, setDraftReady] = useState(false);
    const [scenePreviews, setScenePreviews] = useState([]); // NEW: Store scene previews
    const [duration, setDuration] = useState('concise'); // 'indepth', 'concise', 'shorts'

    const handleFileChange = (e) => {
        setFiles(Array.from(e.target.files));
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        // Allow submission if topic OR files exist
        if (!topic && files.length === 0) return;

        setLoading(true);
        setVideoUrl(null);
        setStatus('starting');
        setDraftReady(false);
        setScenePreviews([]); // Reset scene previews

        try {
            let uploadedPaths = [];
            if (files.length > 0) {
                const formData = new FormData();
                files.forEach(f => formData.append('files', f));
                const uploadRes = await api.uploadFiles(formData);
                uploadedPaths = uploadRes.data.filePaths;
            }

            const res = await api.generateVideo({
                topic: topic || "Auto-Generated from Documents", // Fallback topic
                sourceFilePaths: uploadedPaths,
                depth: duration
            });

            setJobId(res.data.jobId);
            console.log('🎬 Job started:', res.data.jobId);
        } catch (err) {
            console.error('Generation error:', err);
            setProgress('Error starting generation: ' + err.message);
            setLoading(false);
        }
    };

    // Enhanced Polling Effect
    useEffect(() => {
        if (!jobId) return;

        const pollStatus = async () => {
            try {
                const res = await api.checkStatus(jobId);
                const data = res.data;

                console.log('📊 Status update:', data.status, data.progress);

                setStatus(data.status);
                setProgress(data.progress);

                // NEW: Check for scene previews
                if (data.scenePreviews && data.scenePreviews.length > 0) {
                    console.log('🎬 Scene previews available:', data.scenePreviews.length);
                    setScenePreviews(data.scenePreviews);
                }

                // NEW: Check if draft is ready for editing
                if (data.draftReady && !draftReady) {
                    console.log('✅ Draft ready for editing');
                    setDraftReady(true);
                    setLoading(false);

                    // Load scene previews if not already loaded
                    if (!scenePreviews.length) {
                        try {
                            const scenesRes = await api.getScenePreviews(jobId);
                            setScenePreviews(scenesRes.data.scenes);
                        } catch (sceneError) {
                            console.error('Failed to load scenes:', sceneError);
                        }
                    }
                }

                if (data.status === 'complete' || data.finalVideoUrl) {
                    console.log('🎉 Video completed:', data.finalVideoUrl);
                    setVideoUrl(data.finalVideoUrl);
                    setLoading(false);
                    setDraftReady(false);
                }

                if (data.status === 'error') {
                    console.error('❌ Job failed');
                    setLoading(false);
                    setDraftReady(false);
                }

            } catch (err) {
                console.error("Polling error", err);
                // Don't stop polling on temporary errors
            }
        };

        // Initial poll
        pollStatus();

        const interval = setInterval(pollStatus, 3000); // Poll every 3 seconds

        return () => clearInterval(interval);
    }, [jobId, draftReady, scenePreviews.length]);

    // NEW: Handle finalization
    const handleFinalization = () => {
        console.log('🎥 Finalizing video...');
        setDraftReady(false);
        setScenePreviews([]);
    };

    // NEW: Handle scene updates from editing
    const handleSceneUpdate = (sceneId, updates) => {
        setScenePreviews(prev => prev.map(scene =>
            scene.id === sceneId ? { ...scene, ...updates } : scene
        ));
    };

    return (
        <div className="app-container">
            <div className="header">
                <h1>LearnForge Video Studio</h1>
                <p>Create, edit, and perfect educational videos with AI</p>
            </div>

            <div className="grid">
                {/* Left Column: Input */}
                <div>
                    <div className="card">
                        <form onSubmit={handleSubmit}>
                            <div className="input-group">
                                <label>Video Topic</label>
                                <input
                                    type="text"
                                    className="input-field"
                                    placeholder="e.g., How does a Neural Network learn?"
                                    value={topic}
                                    onChange={(e) => setTopic(e.target.value)}
                                />
                            </div>

                            <div className="input-group">
                                <label>Source Materials (Optional PDF)</label>
                                <div style={{ border: '2px dashed #e5e7eb', padding: '2rem', textAlign: 'center', borderRadius: '8px' }}>
                                    <Upload style={{ margin: '0 auto 0.5rem', color: '#9ca3af' }} />
                                    <input type="file" multiple accept=".pdf" onChange={handleFileChange} style={{ display: 'block', margin: '0 auto' }} />
                                </div>
                            </div>

                            <div className="input-group">
                                <label>Video Depth</label>
                                <div className="options-grid">

                                    <label className={`option-card ${duration === 'indepth' ? 'selected' : ''}`}>
                                        <input
                                            type="radio"
                                            name="duration"
                                            value="indepth"
                                            checked={duration === 'indepth'}
                                            onChange={(e) => setDuration(e.target.value)}
                                            style={{ display: 'none' }}
                                        />
                                        <div className="option-title">In-Depth</div>
                                        <div className="option-desc">18-20 Scenes</div>
                                    </label>

                                    <label className={`option-card ${duration === 'concise' ? 'selected' : ''}`}>
                                        <input
                                            type="radio"
                                            name="duration"
                                            value="concise"
                                            checked={duration === 'concise'}
                                            onChange={(e) => setDuration(e.target.value)}
                                            style={{ display: 'none' }}
                                        />
                                        <div className="option-title">Concise</div>
                                        <div className="option-desc">8-10 Scenes</div>
                                    </label>

                                    <label className={`option-card ${duration === 'shorts' ? 'selected' : ''}`}>
                                        <input
                                            type="radio"
                                            name="duration"
                                            value="shorts"
                                            checked={duration === 'shorts'}
                                            onChange={(e) => setDuration(e.target.value)}
                                            style={{ display: 'none' }}
                                        />
                                        <div className="option-title">Shorts</div>
                                        <div className="option-desc">2-4 Scenes</div>
                                    </label>

                                </div>
                            </div>

                            <button type="submit" className="btn btn-primary" disabled={loading || (!topic && files.length === 0)}>
                                <Sparkles size={18} />
                                {loading ? 'Generating...' : 'Generate Video Draft'}
                            </button>
                        </form>
                    </div>

                    {/* Debug Info */}
                    {
                        jobId && (
                            <div className="card debug-card">
                                <strong>System Status:</strong>
                                <div>ID: {jobId}</div>
                                <div>State: {status}</div>
                                <div>Scenes Generated: {scenePreviews.length}</div>
                            </div>
                        )
                    }
                </div >

                {/* Right Column: Status & Output */}
                < div >
                    {/* Show progress tracker during generation */}
                    {
                        (loading || (status && !draftReady && status !== 'complete')) && (
                            <ProgressTracker status={status} progressMsg={progress} />
                        )
                    }

                    {/* Show draft dashboard when ready */}
                    {
                        draftReady && scenePreviews.length > 0 && (
                            <DraftDashboard
                                jobId={jobId}
                                scenes={scenePreviews}
                                onSceneUpdate={handleSceneUpdate}
                                onFinalize={handleFinalization}
                            />
                        )
                    }

                    {/* Show final video when complete */}
                    {
                        videoUrl && !draftReady && (
                            <VideoPlayer videoUrl={videoUrl} />
                        )
                    }

                    {/* Show message if no scenes but draft is ready */}
                    {
                        draftReady && scenePreviews.length === 0 && (
                            <div className="card">
                                <div style={{ textAlign: 'center', padding: '2rem', color: 'var(--text-secondary)' }}>
                                    <p>Waiting for scene previews...</p>
                                </div>
                            </div>
                        )
                    }
                </div >
            </div >
        </div >
    );
};

export default VideoGenerator;