// import React from 'react';
// import { Check, Clock, Play, Video, FileText, Settings } from 'lucide-react';

// const ProgressTracker = ({ currentStatus, progress }) => {
//     const steps = [
//         { id: 'indexing', label: 'Indexing Sources', icon: FileText },
//         { id: 'creating_curriculum', label: 'Creating Curriculum', icon: Settings },
//         { id: 'creating_scenes', label: 'Creating Scenes', icon: Video },
//         { id: 'generating_audio', label: 'Generating Audio', icon: Play },
//         { id: 'compiling_video', label: 'Compiling Video', icon: Video },
//         { id: 'complete', label: 'Complete', icon: Check }
//     ];

//     const getStepStatus = (stepId) => {
//         const stepIndex = steps.findIndex(step => step.id === stepId);
//         const currentIndex = steps.findIndex(step => step.id === currentStatus);

//         if (stepIndex < currentIndex) return 'complete';
//         if (stepIndex === currentIndex) return 'active';
//         return 'pending';
//     };

//     const currentStepIndex = steps.findIndex(step => step.id === currentStatus);
//     const progressPercentage = ((currentStepIndex + 1) / steps.length) * 100;

//     return (
//         <div className="progress-container">
//             <div className="flex items-center justify-between mb-4">
//                 <h3 className="text-lg font-semibold text-gray-800">Generation Progress</h3>
//                 <span className="text-sm text-gray-600">
//                     Step {currentStepIndex + 1} of {steps.length}
//                 </span>
//             </div>

//             <div className="progress-bar">
//                 <div
//                     className="progress-fill"
//                     style={{ width: `${progressPercentage}%` }}
//                 />
//             </div>

//             <div className="progress-steps">
//                 {steps.map((step, index) => {
//                     const status = getStepStatus(step.id);
//                     const Icon = step.icon;

//                     return (
//                         <div
//                             key={step.id}
//                             className={`progress-step ${status === 'active' ? 'step-active' : ''} ${status === 'complete' ? 'step-complete' : ''}`}
//                         >
//                             <div className="step-indicator">
//                                 {status === 'complete' ? (
//                                     <Check size={8} color="white" />
//                                 ) : status === 'active' ? (
//                                     <Clock size={8} color="white" />
//                                 ) : null}
//                             </div>
//                             <div className="step-label">{step.label}</div>
//                             {status === 'active' && (
//                                 <div className="text-xs text-green-600 mt-1">
//                                     {progress || 'Processing...'}
//                                 </div>
//                             )}
//                         </div>
//                     );
//                 })}
//             </div>
//         </div>
//     );
// };

// export default ProgressTracker; 

import React from 'react';
import { CheckCircle2, Circle, Loader2 } from 'lucide-react';

// Maps backend STATUS (what is happening NOW) to the step that represents it.
// The keys here correspond to the 'status' field returned by the backend.
const statusToStepIndex = {
    'starting': 0,              // Analyzing Sources
    'indexing_sources': 0,      // Analyzing Sources
    'creating_curriculum': 1,   // Designing Curriculum (we have sources, now making plan)
    'creating_scenes': 2,       // Generating Scenes (plan done, now generating)
    'generating_audio': 3,      // Synthesizing Voice (scenes done, now audio)
    'draft_ready': 4,           // Draft Ready
    'compiling_video': 5,       // Rendering Final Video
    'complete': 6               // All done
};

const steps = [
    { label: 'Analyzing Sources' },
    { label: 'Designing Curriculum' },
    { label: 'Generating Scenes (AI)' },
    { label: 'Synthesizing Voice' },
    { label: 'Draft Ready for Editing' },
    { label: 'Rendering Final Video' }
];

const ProgressTracker = ({ status, progressMsg }) => {
    // Default to 0 if status unknown, or specific index
    // If status is 'complete', currentStepIndex is 6 (past all steps)
    const currentStepIndex = statusToStepIndex[status] !== undefined ? statusToStepIndex[status] : 0;
    const isComplete = status === 'complete';

    return (
        <div className="card">
            <h3 className="text-xl font-bold mb-4">Generation Progress</h3>

            <div className="space-y-4">
                {steps.map((step, idx) => {
                    let stepState = 'pending';

                    if (isComplete) {
                        stepState = 'done';
                    } else if (idx < currentStepIndex) {
                        stepState = 'done';
                    } else if (idx === currentStepIndex) {
                        stepState = 'active';
                    }

                    // Special case: If draft ready, steps before it are done, draft ready is done/active?
                    // Actually, if status is 'draft_ready' (4), then 0,1,2,3 are done. 4 is active.
                    // If status is 'compiling_video' (5), 4 is done.

                    return (
                        <div key={idx} style={{ display: 'flex', alignItems: 'center', gap: '10px' }}>
                            {stepState === 'done' && <CheckCircle2 color="#10b981" />}
                            {stepState === 'active' && <Loader2 className="animate-spin" color="#3b82f6" />}
                            {stepState === 'pending' && <Circle color="#9ca3af" />}

                            <span style={{
                                fontWeight: stepState === 'active' ? 'bold' : 'normal',
                                color: stepState === 'pending' ? '#9ca3af' : '#1f2937'
                            }}>
                                {step.label}
                            </span>
                        </div>
                    );
                })}
            </div>

            <div style={{ marginTop: '1rem', padding: '1rem', background: '#eff6ff', borderRadius: '8px', color: '#1e40af', fontSize: '0.9rem' }}>
                <div style={{ fontWeight: 'bold', marginBottom: '4px' }}>Current Action:</div>
                {progressMsg || 'Waiting to start...'}
            </div>
        </div>
    );
};

export default ProgressTracker;