// import React from 'react';
// import { Play, Download, RefreshCw } from 'lucide-react';

// const VideoPlayer = ({ videoUrl, jobId, onRegenerate }) => {
//     const handleDownload = () => {
//         if (videoUrl) {
//             const link = document.createElement('a');
//             link.href = videoUrl;
//             link.download = `careerbuildai-video-${jobId}.mp4`;
//             document.body.appendChild(link);
//             link.click();
//             document.body.removeChild(link);
//         }
//     };

//     if (!videoUrl) {
//         return (
//             <div className="card text-center">
//                 <div className="text-gray-500 mb-4">
//                     <Video size={64} className="mx-auto mb-4 opacity-50" />
//                     <p>Video will appear here once generation is complete</p>
//                 </div>
//             </div>
//         );
//     }

//     return (
//         <div className="card">
//             <div className="flex items-center justify-between mb-4">
//                 <h3 className="text-xl font-semibold text-gray-800">Generated Video</h3>
//                 <div className="flex gap-2">
//                     <button
//                         onClick={handleDownload}
//                         className="btn btn-secondary"
//                     >
//                         <Download size={16} />
//                         Download
//                     </button>
//                     <button
//                         onClick={onRegenerate}
//                         className="btn btn-secondary"
//                     >
//                         <RefreshCw size={16} />
//                         Regenerate
//                     </button>
//                 </div>
//             </div>

//             <div className="video-player">
//                 <video controls autoPlay className="w-full">
//                     <source src={videoUrl} type="video/mp4" />
//                     Your browser does not support the video tag.
//                 </video>
//             </div>

//             <div className="mt-4 text-sm text-gray-600">
//                 <p>Video generated successfully! You can download it or generate a new one with different parameters.</p>
//             </div>
//         </div>
//     );
// };

// export default VideoPlayer; 

import React from 'react';
import { Download } from 'lucide-react';

const VideoPlayer = ({ videoUrl }) => {
    if (!videoUrl) return null;

    return (
        <div className="card">
            <h2 className="text-xl font-bold mb-4">Your Video is Ready! 🎉</h2>
            <div style={{ borderRadius: '12px', overflow: 'hidden', background: '#000' }}>
                <video controls width="100%" autoPlay>
                    <source src={videoUrl} type="video/mp4" />
                    Your browser does not support the video tag.
                </video>
            </div>
            <div style={{ marginTop: '1rem', textAlign: 'right' }}>
                <a href={videoUrl} download className="btn btn-primary" style={{ textDecoration: 'none', display: 'inline-flex', width: 'auto' }}>
                    <Download size={18} /> Download Video
                </a>
            </div>
        </div>
    );
};

export default VideoPlayer;