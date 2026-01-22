// import React, { useState, useEffect } from 'react';
// import { Sparkles, Download, Edit3, Play } from 'lucide-react';
// import * as api from '../services/api';
// import SceneEditor from './SceneEditor';

// const DraftDashboard = ({ jobId, scenes, onSceneUpdate, onFinalize }) => {
//     const [scenes, setScenes] = useState([]);
//     const [isLoading, setIsLoading] = useState(true);
//     const [isFinalizing, setIsFinalizing] = useState(false);
//     // useEffect(() => {
//     //     loadScenePreviews();
//     //     const interval = setInterval(loadScenePreviews, 3000); // Refresh every 3 seconds
//     //     return () => clearInterval(interval);
//     // }, [jobId]);


//     const loadScenePreviews = async () => {
//         try {
//             const response = await api.getScenePreviews(jobId);
//             setScenes(response.data.scenes);
//             setIsLoading(false);
//         } catch (error) {
//             console.error('Failed to load scenes:', error);
//         }
//     };

//     const handleSceneUpdate = (sceneId, updates) => {
//         setScenes(prev => prev.map(scene =>
//             scene.id === sceneId ? { ...scene, ...updates } : scene
//         ));
//     };

//     const handleFinalize = async () => {
//         setIsFinalizing(true);
//         try {
//             await api.finalizeVideo(jobId);
//             onFinalize();
//         } catch (error) {
//             console.error('Finalization failed:', error);
//             alert('Finalization failed: ' + error.response?.data?.error || error.message);
//         } finally {
//             setIsFinalizing(false);
//         }
//     };

//     if (isLoading) {
//         return (
//             <div className="card">
//                 <div style={{ textAlign: 'center', padding: '2rem' }}>
//                     <div className="animate-spin" style={{ margin: '0 auto 1rem', width: '40px', height: '40px', border: '4px solid #e5e7eb', borderTop: '4px solid #6366f1', borderRadius: '50%' }}></div>
//                     <p>Loading scene previews...</p>
//                 </div>
//             </div>
//         );
//     }

//     return (
//         <div className="card">
//             <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '2rem' }}>
//                 <div>
//                     <h2 style={{ fontSize: '1.5rem', fontWeight: 'bold', marginBottom: '0.5rem' }}>
//                         🎬 Video Draft Ready!
//                     </h2>
//                     <p style={{ color: '#6b7280' }}>
//                         Review and edit each scene. Use AI to make instant changes.
//                     </p>
//                 </div>
//                 <button
//                     onClick={handleFinalize}
//                     disabled={isFinalizing}
//                     className="btn btn-primary"
//                     style={{ width: 'auto' }}
//                 >
//                     {isFinalizing ? 'Finalizing...' : (
//                         <>
//                             <Sparkles size={18} />
//                             Finalize Video
//                         </>
//                     )}
//                 </button>
//             </div>

//             <div style={{ marginBottom: '2rem', background: '#f0f9ff', padding: '1rem', borderRadius: '8px', border: '1px solid #bae6fd' }}>
//                 <h3 style={{ fontWeight: '600', marginBottom: '0.5rem', color: '#0369a1' }}>💡 How to Edit</h3>
//                 <ul style={{ color: '#0c4a6e', listStyle: 'none', padding: 0 }}>
//                     <li style={{ marginBottom: '0.25rem' }}>• Click the <strong>edit icon</strong> on any scene</li>
//                     <li style={{ marginBottom: '0.25rem' }}>• Type instructions like <em>"Make circles red"</em> or <em>"Add title"</em></li>
//                     <li style={{ marginBottom: '0.25rem' }}>• Click the <strong>refresh icon</strong> to regenerate narration</li>
//                     <li>• Click <strong>Finalize Video</strong> when you're happy with all scenes</li>
//                 </ul>
//             </div>

//             <div className="scenes-container">
//                 {scenes.map(scene => (
//                     <SceneEditor
//                         key={scene.id}
//                         scene={scene}
//                         jobId={jobId}
//                         onSceneUpdate={handleSceneUpdate}
//                     />
//                 ))}
//             </div>

//             {scenes.length === 0 && (
//                 <div style={{ textAlign: 'center', padding: '3rem', color: '#6b7280' }}>
//                     <p>No scenes available yet. Please wait for generation to complete.</p>
//                 </div>
//             )}
//         </div>
//     );
// };

// export default DraftDashboard; 

import React, { useState } from 'react';
import { Sparkles, Download, Edit3, Play } from 'lucide-react';
import * as api from '../services/api';
import SceneEditor from './SceneEditor';

const DraftDashboard = ({ jobId, scenes, onSceneUpdate, onFinalize }) => {
    const [isFinalizing, setIsFinalizing] = useState(false);

    // REMOVED: Internal scenes state and useEffect
    // We now use the scenes prop passed from VideoGenerator

    const handleFinalize = async () => {
        setIsFinalizing(true);
        try {
            await api.finalizeVideo(jobId);
            onFinalize();
        } catch (error) {
            console.error('Finalization failed:', error);
            alert('Finalization failed: ' + error.response?.data?.error || error.message);
        } finally {
            setIsFinalizing(false);
        }
    };

    // Show loading state if scenes are not yet available
    if (!scenes || scenes.length === 0) {
        return (
            <div className="card">
                <div style={{ textAlign: 'center', padding: '2rem' }}>
                    <div className="animate-spin" style={{ margin: '0 auto 1rem', width: '40px', height: '40px', border: '4px solid #e5e7eb', borderTop: '4px solid #6366f1', borderRadius: '50%' }}></div>
                    <p>Loading scene previews...</p>
                </div>
            </div>
        );
    }

    return (
        <div className="card">
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '2rem' }}>
                <div>
                    <h2 style={{ fontSize: '1.5rem', fontWeight: 'bold', marginBottom: '0.5rem' }}>
                        🎬 Video Draft Ready!
                    </h2>
                    <p style={{ color: '#6b7280' }}>
                        Review and edit each scene. Use AI to make instant changes.
                    </p>
                </div>
                <button
                    onClick={handleFinalize}
                    disabled={isFinalizing}
                    className="btn btn-primary"
                    style={{ width: 'auto' }}
                >
                    {isFinalizing ? 'Finalizing...' : (
                        <>
                            <Sparkles size={18} />
                            Finalize Video
                        </>
                    )}
                </button>
            </div>

            <div style={{ marginBottom: '2rem', background: '#f0f9ff', padding: '1rem', borderRadius: '8px', border: '1px solid #bae6fd' }}>
                <h3 style={{ fontWeight: '600', marginBottom: '0.5rem', color: '#0369a1' }}>💡 How to Edit</h3>
                <ul style={{ color: '#0c4a6e', listStyle: 'none', padding: 0 }}>
                    <li style={{ marginBottom: '0.25rem' }}>• Click the <strong>edit icon</strong> on any scene</li>
                    <li style={{ marginBottom: '0.25rem' }}>• Type instructions like <em>"Make circles red"</em> or <em>"Add title"</em></li>
                    <li style={{ marginBottom: '0.25rem' }}>• Click the <strong>refresh icon</strong> to regenerate narration</li>
                    <li>• Click <strong>Finalize Video</strong> when you're happy with all scenes</li>
                </ul>
            </div>

            <div className="scenes-container">
                {scenes.map(scene => (
                    <SceneEditor
                        key={scene.id}
                        scene={scene}
                        jobId={jobId}
                        onSceneUpdate={onSceneUpdate}  // Pass the prop directly to SceneEditor
                    />
                ))}
            </div>
        </div>
    );
};

export default DraftDashboard;