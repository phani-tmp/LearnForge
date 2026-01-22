import React, { useState } from 'react';
import { Edit3, Play, RotateCcw, CheckCircle } from 'lucide-react';
import * as api from '../services/api';

const SceneEditor = ({ scene, jobId, onSceneUpdate }) => {
    const [isEditing, setIsEditing] = useState(false);
    const [editInstruction, setEditInstruction] = useState('');
    const [isUpdating, setIsUpdating] = useState(false);
    const [isRegenerating, setIsRegenerating] = useState(false);
    const [editProgress, setEditProgress] = useState(''); // ADD THIS LINE

    const handleEditSubmit = async (e) => {
        e.preventDefault();
        if (!editInstruction.trim()) return;

        setIsUpdating(true);
        setEditProgress('Starting AI editing...');

        try {
            setEditProgress('Generating code with AI...');
            const response = await api.editScene({
                jobId,
                sceneId: scene.id,
                instruction: editInstruction,
                currentCode: scene.rawInnerCode
            });

            setEditProgress('Rendering updated animation...');

            onSceneUpdate(scene.id, {
                videoUrl: response.data.newVideoUrl,
                manimCode: response.data.modifiedCode,
                rawInnerCode: response.data.modifiedCode
            });

            setEditInstruction('');
            setIsEditing(false);
            setEditProgress('');

        } catch (error) {
            console.error('Edit failed:', error);
            const errorMsg = error.response?.data?.error || error.message;
            alert(`Edit failed: ${errorMsg}`);
        } finally {
            setIsUpdating(false);
            setEditProgress('');
        }
    };

    const handleRegenerateNarration = async () => {
        setIsRegenerating(true);
        try {
            const response = await api.regenerateNarration({
                jobId,
                sceneId: scene.id,
                objective: scene.objective
            });

            onSceneUpdate(scene.id, {
                narration: response.data.newNarration,
                audioUrl: response.data.newAudioUrl
            });
        } catch (error) {
            console.error('Narration regeneration failed:', error);
            alert('Narration regeneration failed');
        } finally {
            setIsRegenerating(false);
        }
    };

    return (
        <div className="card" style={{ border: '2px solid #e5e7eb', marginBottom: '1rem' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1rem' }}>
                <h3 style={{ fontWeight: 'bold', color: '#374151' }}>{scene.title}</h3>
                <div style={{ display: 'flex', gap: '0.5rem' }}>
                    <button
                        onClick={() => setIsEditing(!isEditing)}
                        className="btn"
                        style={{
                            background: isEditing ? '#6366f1' : '#f3f4f6',
                            color: isEditing ? 'white' : '#374151',
                            padding: '0.5rem'
                        }}
                    >
                        <Edit3 size={16} />
                    </button>
                    <button
                        onClick={handleRegenerateNarration}
                        disabled={isRegenerating}
                        className="btn"
                        style={{
                            background: '#f0f9ff',
                            color: '#0369a1',
                            padding: '0.5rem',
                            opacity: isRegenerating ? 0.6 : 1
                        }}
                    >
                        <RotateCcw size={16} className={isRegenerating ? 'animate-spin' : ''} />
                    </button>
                </div>
            </div>

            {/* Progress Display - MOVED TO CORRECT POSITION */}
            {isUpdating && (
                <div style={{
                    background: '#f0f9ff',
                    padding: '0.5rem',
                    borderRadius: '4px',
                    marginBottom: '1rem',
                    fontSize: '0.875rem',
                    color: '#0369a1',
                    border: '1px solid #bae6fd'
                }}>
                    ⏳ {editProgress}
                </div>
            )}

            <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '1rem', marginBottom: '1rem' }}>
                {/* Video Preview */}
                <div>
                    <div style={{ borderRadius: '8px', overflow: 'hidden', background: '#000', position: 'relative' }}>
                        <video
                            controls
                            width="100%"
                            style={{ maxHeight: '200px', display: 'block' }}
                            key={scene.videoUrl}
                        >
                            <source src={scene.videoUrl} type="video/mp4" />
                            Your browser does not support the video tag.
                        </video>
                        {isUpdating && (
                            <div style={{
                                position: 'absolute',
                                top: 0,
                                left: 0,
                                right: 0,
                                bottom: 0,
                                background: 'rgba(0,0,0,0.7)',
                                display: 'flex',
                                alignItems: 'center',
                                justifyContent: 'center',
                                color: 'white',
                                fontSize: '0.875rem'
                            }}>
                                Updating scene...
                            </div>
                        )}
                    </div>
                </div>

                {/* Narration */}
                <div style={{ background: '#f8fafc', padding: '1rem', borderRadius: '8px', position: 'relative' }}>
                    <h4 style={{ fontWeight: '600', marginBottom: '0.5rem', color: '#475569' }}>Narration</h4>
                    <p style={{ color: '#64748b', lineHeight: '1.5' }}>{scene.narration}</p>
                    <div style={{ marginTop: '0.5rem', fontSize: '0.875rem', color: '#94a3b8' }}>
                        Duration: {scene.duration}s
                    </div>
                    {isRegenerating && (
                        <div style={{
                            position: 'absolute',
                            top: 0,
                            left: 0,
                            right: 0,
                            bottom: 0,
                            background: 'rgba(248,250,252,0.9)',
                            display: 'flex',
                            alignItems: 'center',
                            justifyContent: 'center',
                            fontSize: '0.875rem',
                            color: '#64748b'
                        }}>
                            Regenerating narration...
                        </div>
                    )}
                </div>
            </div>

            {/* AI Editing Interface */}
            {isEditing && (
                <div style={{ borderTop: '1px solid #e5e7eb', paddingTop: '1rem' }}>
                    <form onSubmit={handleEditSubmit}>
                        <div style={{ marginBottom: '1rem' }}>
                            <label style={{ display: 'block', fontWeight: '600', marginBottom: '0.5rem' }}>
                                AI Editor Instructions
                            </label>
                            <input
                                type="text"
                                value={editInstruction}
                                onChange={(e) => setEditInstruction(e.target.value)}
                                placeholder="e.g., Make the circles red, Add more text, Speed up animations..."
                                className="input-field"
                                style={{ width: '100%' }}
                                disabled={isUpdating}
                            />
                            <div style={{ fontSize: '0.875rem', color: '#6b7280', marginTop: '0.25rem' }}>
                                Describe the changes you want in natural language
                            </div>
                        </div>
                        <div style={{ display: 'flex', gap: '0.5rem' }}>
                            <button
                                type="submit"
                                disabled={isUpdating || !editInstruction.trim()}
                                className="btn btn-primary"
                                style={{ width: 'auto' }}
                            >
                                {isUpdating ? 'Updating...' : 'Apply Changes'}
                            </button>
                            <button
                                type="button"
                                onClick={() => {
                                    setIsEditing(false);
                                    setEditInstruction('');
                                }}
                                className="btn"
                                style={{ background: '#f3f4f6', color: '#374151', width: 'auto' }}
                                disabled={isUpdating}
                            >
                                Cancel
                            </button>
                        </div>
                    </form>
                </div>
            )}
        </div>
    );
};

export default SceneEditor;