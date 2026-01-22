import React, { useEffect, useState } from 'react';
import { db } from '../firebase';
import { collection, query, where, getDocs, orderBy } from 'firebase/firestore';
import { useAuth } from '../contexts/AuthContext';

const Library = () => {
    const { currentUser } = useAuth();
    const [videos, setVideos] = useState([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        const fetchVideos = async () => {
            if (!currentUser) return;
            try {
                // Firestore requires an index for composite queries (where + orderBy).
                // If this fails, check console for the index creation link.
                // For now, let's try client-side sorting if index is missing, or just simple query first.
                // Actually, let's keep it simple: just where(userId) and sort carefully.
                const q = query(
                    collection(db, "videos"),
                    where("userId", "==", currentUser.uid)
                );

                const querySnapshot = await getDocs(q);
                let vidList = querySnapshot.docs.map(doc => ({
                    id: doc.id,
                    ...doc.data()
                }));

                // Client-side sort to avoid index requirements immediately
                vidList.sort((a, b) => b.createdAt?.seconds - a.createdAt?.seconds);

                setVideos(vidList);
            } catch (error) {
                console.error("Error fetching library:", error);
            } finally {
                setLoading(false);
            }
        };

        fetchVideos();
    }, [currentUser]);

    if (loading) return <div style={{ color: 'var(--text-primary)', padding: '2rem' }}>Loading Library...</div>;

    return (
        <div className="library-container" style={{ padding: '2rem', maxWidth: '1200px', margin: '0 auto' }}>
            <h2 className="header-title" style={{ marginBottom: '2rem' }}>My Library</h2>
            {videos.length === 0 ? (
                <div style={{ textAlign: 'center', marginTop: '4rem' }}>
                    <p style={{ color: 'var(--text-secondary)' }}>No videos yet. Create one!</p>
                </div>
            ) : (
                <div className="options-grid" style={{ gridTemplateColumns: 'repeat(auto-fill, minmax(300px, 1fr))' }}>
                    {videos.map(video => (
                        <div key={video.id} className="option-card" style={{ cursor: 'default' }}>
                            <h3 style={{ marginBottom: '0.5rem', fontSize: '1.1rem' }}>{video.title}</h3>
                            <p style={{ fontSize: '0.8rem', color: 'var(--text-secondary)', marginBottom: '1rem' }}>
                                {video.createdAt ? new Date(video.createdAt.seconds * 1000).toLocaleDateString() : 'Unknown Date'}
                            </p>
                            <video
                                src={video.url}
                                controls
                                preload="metadata"
                                style={{ width: '100%', borderRadius: '8px', backgroundColor: '#000' }}
                            />
                        </div>
                    ))}
                </div>
            )}
        </div>
    );
};

export default Library;
