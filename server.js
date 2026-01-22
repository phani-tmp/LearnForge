

// import express from 'express';
// import cors from 'cors';
// import multer from 'multer';
// import path from 'path';
// import fs from 'fs';
// import { fileURLToPath } from 'url';
// import { app as videoApp, jobInstances } from './agent.js'; // Note the ./src path!

// // --- ESM FIX FOR __dirname ---
// const __filename = fileURLToPath(import.meta.url);
// const __dirname = path.dirname(__filename);

// const server = express();
// const PORT = 3001;

// // Middleware
// server.use(cors());
// server.use(express.json());

// // Serve static files
// server.use('/temp', express.static(path.join(__dirname, 'temp')));
// server.use('/videos', express.static(path.join(__dirname, 'videos')));

// // Ensure directories exist
// ['temp/uploads', 'temp/jobs', 'videos', 'temp/manim_output'].forEach(dir => {
//     const fullPath = path.join(__dirname, dir);
//     if (!fs.existsSync(fullPath)) {
//         fs.mkdirSync(fullPath, { recursive: true });
//     }
// });

// // File upload config
// const storage = multer.diskStorage({
//     destination: (req, file, cb) => {
//         cb(null, path.join(__dirname, 'temp', 'uploads'));
//     },
//     filename: (req, file, cb) => {
//         const cleanName = file.originalname.replace(/[^a-zA-Z0-9.]/g, '_');
//         cb(null, `${Date.now()}-${cleanName}`);
//     }
// });

// const upload = multer({ storage });

// // --- ROUTES ---

// server.get('/api/health', (req, res) => {
//     res.json({ status: 'OK', jobs: Object.keys(jobInstances).length });
// });

// server.post('/api/upload', upload.array('files'), (req, res) => {
//     if (!req.files) return res.status(400).json({ error: 'No files' });
//     const filePaths = req.files.map(f => f.path);
//     res.json({ success: true, filePaths });
// });

// server.post('/api/video/generate', async (req, res) => {
//     try {
//         const { topic, sourceFilePaths = [] } = req.body;
//         if (!topic) return res.status(400).json({ error: 'Topic required' });

//         const jobId = `job_${Date.now()}`;

//         const initialState = {
//             jobId,
//             topic,
//             sourceFilePaths,
//             documents: [],
//             curriculum: {},
//             scenes: [],
//             audioFilePaths: [],
//             finalVideoUrl: "",
//             status: "starting",
//             progress: "Initializing..."
//         };

//         // Store initial state
//         jobInstances[jobId] = { state: initialState };

//         // Invoke Graph (Fire and forget)
//         videoApp.invoke(initialState).catch(err => {
//             console.error(`Background Job ${jobId} Failed:`, err);
//             if (jobInstances[jobId]) {
//                 jobInstances[jobId].state.status = 'error';
//                 jobInstances[jobId].state.progress = err.message;
//             }
//         });

//         res.json({ success: true, jobId, message: 'Started' });

//     } catch (error) {
//         console.error(error);
//         res.status(500).json({ error: error.message });
//     }
// });

// server.get('/api/video/status/:jobId', (req, res) => {
//     const job = jobInstances[req.params.jobId];
//     if (!job) return res.status(404).json({ error: 'Not found' });
//     res.json({ success: true, ...job.state });
// });

// server.listen(PORT, () => {
//     console.log(`🚀 Server running on http://localhost:${PORT}`);
// }); 




// import express from 'express';
// import cors from 'cors';
// import multer from 'multer';
// import path from 'path';
// import fs from 'fs';
// import { fileURLToPath } from 'url';
// import { app as videoApp, jobInstances } from './agent.js';

// // --- ESM FIX FOR __dirname ---
// const __filename = fileURLToPath(import.meta.url);
// const __dirname = path.dirname(__filename);

// const server = express();
// const PORT = 3001;

// // Middleware
// server.use(cors());
// server.use(express.json({ limit: '50mb' }));
// server.use(express.urlencoded({ extended: true, limit: '50mb' }));

// // Serve static files
// server.use('/temp', express.static(path.join(__dirname, 'temp')));
// server.use('/videos', express.static(path.join(__dirname, 'videos')));

// // Ensure directories exist
// ['temp/uploads', 'temp/jobs', 'videos', 'temp/manim_output'].forEach(dir => {
//     const fullPath = path.join(__dirname, dir);
//     if (!fs.existsSync(fullPath)) {
//         fs.mkdirSync(fullPath, { recursive: true });
//     }
// });

// // File upload config
// const storage = multer.diskStorage({
//     destination: (req, file, cb) => {
//         cb(null, path.join(__dirname, 'temp', 'uploads'));
//     },
//     filename: (req, file, cb) => {
//         const cleanName = file.originalname.replace(/[^a-zA-Z0-9.]/g, '_');
//         cb(null, `${Date.now()}-${cleanName}`);
//     }
// });

// const upload = multer({ storage });

// // --- ENHANCED ROUTES ---

// server.get('/api/health', (req, res) => {
//     res.json({
//         status: 'OK',
//         jobs: Object.keys(jobInstances).length,
//         features: ['AI Video Generation', 'Real-time Editing', 'Scene Previews']
//     });
// });

// server.post('/api/upload', upload.array('files'), (req, res) => {
//     if (!req.files) return res.status(400).json({ error: 'No files' });
//     const filePaths = req.files.map(f => f.path);
//     res.json({ success: true, filePaths });
// });

// // Main video generation (Draft First)
// server.post('/api/video/generate', async (req, res) => {
//     try {
//         const { topic, sourceFilePaths = [] } = req.body;
//         if (!topic) return res.status(400).json({ error: 'Topic required' });

//         const jobId = `job_${Date.now()}`;

//         const initialState = {
//             jobId,
//             topic,
//             sourceFilePaths,
//             documents: [],
//             curriculum: {},
//             scenes: [],
//             audioFilePaths: [],
//             finalVideoUrl: "",
//             status: "starting",
//             progress: "Initializing...",
//             // New fields for editing workflow
//             draftReady: false,
//             scenePreviews: [],
//             manimCodes: {} // Store individual scene codes for editing
//         };

//         // Store initial state
//         jobInstances[jobId] = { state: initialState };

//         // Invoke Graph (Fire and forget)
//         videoApp.invoke(initialState)
//             .then(result => {
//                 // Mark draft as ready when scenes are created
//                 if (jobInstances[jobId]) {
//                     jobInstances[jobId].state.draftReady = true;
//                     jobInstances[jobId].state.status = 'draft_ready';

//                     // Store scene previews for the dashboard
//                     jobInstances[jobId].state.scenePreviews = result.scenes.map(scene => ({
//                         id: scene.id,
//                         title: scene.title,
//                         videoUrl: scene.slidePath,
//                         narration: scene.narration,
//                         duration: scene.durationSec
//                     }));
//                 }
//             })
//             .catch(err => {
//                 console.error(`Background Job ${jobId} Failed:`, err);
//                 if (jobInstances[jobId]) {
//                     jobInstances[jobId].state.status = 'error';
//                     jobInstances[jobId].state.progress = err.message;
//                 }
//             });

//         res.json({
//             success: true,
//             jobId,
//             message: 'Video generation started',
//             workflow: 'draft_first_refine_later'
//         });

//     } catch (error) {
//         console.error(error);
//         res.status(500).json({ error: error.message });
//     }
// });

// // Get detailed scene information for dashboard
// server.get('/api/video/scenes/:jobId', (req, res) => {
//     const job = jobInstances[req.params.jobId];
//     if (!job) return res.status(404).json({ error: 'Job not found' });

//     const scenes = job.state.scenePreviews || [];
//     res.json({
//         success: true,
//         scenes,
//         draftReady: job.state.draftReady || false,
//         status: job.state.status
//     });
// });

// // AI-Powered Scene Editing
// server.post('/api/video/edit-scene', async (req, res) => {
//     try {
//         const { jobId, sceneId, instruction, currentCode } = req.body;

//         if (!jobId || !sceneId || !instruction) {
//             return res.status(400).json({ error: 'Missing required fields' });
//         }

//         const job = jobInstances[jobId];
//         if (!job) return res.status(404).json({ error: 'Job not found' });

//         console.log(`[${jobId}] 🎬 AI Editing Scene ${sceneId}: "${instruction}"`);

//         // Use AI to modify the code
//         const { editManimCodeWithAI, renderIndividualScene } = await import('./agent.js');
//         const modifiedCode = await editManimCodeWithAI(currentCode, instruction);

//         // Re-render the scene
//         const jobDir = path.join(__dirname, 'temp', 'jobs', jobId);
//         const newVideoPath = await renderIndividualScene(jobId, sceneId, modifiedCode, jobDir);

//         // Update the job state
//         const sceneIndex = job.state.scenes.findIndex(s => s.id === sceneId);
//         if (sceneIndex !== -1) {
//             job.state.scenes[sceneIndex].slidePath = newVideoPath;
//             job.state.scenes[sceneIndex].manimCode = modifiedCode;
//         }

//         // Update preview
//         const previewIndex = job.state.scenePreviews.findIndex(p => p.id === sceneId);
//         if (previewIndex !== -1) {
//             job.state.scenePreviews[previewIndex].videoUrl = newVideoPath;
//         }

//         res.json({
//             success: true,
//             message: 'Scene updated successfully',
//             newVideoUrl: newVideoPath,
//             modifiedCode: modifiedCode
//         });

//     } catch (error) {
//         console.error('Scene editing failed:', error);
//         res.status(500).json({ error: error.message });
//     }
// });

// // Regenerate narration for a scene
// server.post('/api/video/regenerate-narration', async (req, res) => {
//     try {
//         const { jobId, sceneId, objective } = req.body;

//         const job = jobInstances[jobId];
//         if (!job) return res.status(404).json({ error: 'Job not found' });

//         const { callTextApiModel, generateProfessionalAudio } = await import('./agent.js');

//         // Generate new narration
//         const narrationPrompt = `Write a clear, engaging 2-sentence professional narration (25-35 words total) for an educational video scene about: "${objective}". Make it educational, professional, and suitable for voice-over. Output ONLY the narration text.`;
//         const newNarration = await callTextApiModel(narrationPrompt);

//         // Generate new audio
//         const jobDir = path.join(__dirname, 'temp', 'jobs', jobId);
//         const ttsResult = await generateProfessionalAudio(newNarration, sceneId);
//         const newAudioPath = path.join(jobDir, `updated_audio_${sceneId}.mp3`);
//         await fs.writeFile(newAudioPath, Buffer.from(ttsResult.audioContent, 'base64'));

//         // Update scene with new audio
//         const sceneIndex = job.state.scenes.findIndex(s => s.id === sceneId);
//         if (sceneIndex !== -1) {
//             job.state.scenes[sceneIndex].narration = newNarration;
//             job.state.scenes[sceneIndex].audioPath = newAudioPath;
//         }

//         // Update preview
//         const previewIndex = job.state.scenePreviews.findIndex(p => p.id === sceneId);
//         if (previewIndex !== -1) {
//             job.state.scenePreviews[previewIndex].narration = newNarration;
//         }

//         res.json({
//             success: true,
//             newNarration,
//             newAudioUrl: newAudioPath
//         });

//     } catch (error) {
//         console.error('Narration regeneration failed:', error);
//         res.status(500).json({ error: error.message });
//     }
// });

// // Final video compilation
// // Final video compilation
// // Final video compilation (Manual trigger)
// server.post('/api/video/finalize', async (req, res) => {
//     try {
//         const { jobId } = req.body;
//         const job = jobInstances[jobId];
//         if (!job) return res.status(404).json({ error: 'Job not found' });

//         console.log(`[${jobId}] 🎥 Finalizing video compilation...`);

//         // Import the manual compile function
//         const { compileVideoNode } = await import('./agent.js');

//         // Manually execute the compilation logic
//         const result = await compileVideoNode(job.state);

//         res.json({
//             success: true,
//             finalVideoUrl: result.finalVideoUrl,
//             message: 'Video finalized successfully'
//         });

//     } catch (error) {
//         console.error('Final compilation failed:', error);
//         res.status(500).json({ error: error.message });
//     }
// });

// // Get scene previews for dashboard
// server.get('/api/video/scenes/:jobId', async (req, res) => {
//     try {
//         const { jobId } = req.params;
//         const job = jobInstances[jobId];

//         if (!job) return res.status(404).json({ error: 'Job not found' });

//         res.json({
//             scenes: job.state.scenes || [],
//             draftReady: job.state.draftReady || false
//         });
//     } catch (error) {
//         res.status(500).json({ error: error.message });
//     }
// });

// server.listen(PORT, () => {
//     console.log(`🚀 Intelligent Video Engine running on http://localhost:${PORT}`);
//     console.log('🎯 Features: Draft-First Workflow • AI-Powered Editing • Real-time Previews');
// }); 

import express from 'express';
import cors from 'cors';
import multer from 'multer';
import path from 'path';
import fs from 'fs';
import { fileURLToPath } from 'url';
import { app as videoApp, jobInstances } from './agent.js';
import { db, bucket } from './cloud.js'; // Centralized Cloud Config



const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const server = express();
const PORT = 3001;

server.use(cors());
server.use(express.json({ limit: '50mb' }));
server.use(express.urlencoded({ extended: true, limit: '50mb' }));
server.use('/temp', express.static(path.join(__dirname, 'temp')));
server.use('/videos', express.static(path.join(__dirname, 'videos')));

['temp/uploads', 'temp/jobs', 'videos', 'temp/manim_output'].forEach(dir => {
    const fullPath = path.join(__dirname, dir);
    if (!fs.existsSync(fullPath)) fs.mkdirSync(fullPath, { recursive: true });
});

const storage = multer.diskStorage({
    destination: (req, file, cb) => cb(null, path.join(__dirname, 'temp', 'uploads')),
    filename: (req, file, cb) => cb(null, `${Date.now()}-${file.originalname.replace(/[^a-zA-Z0-9.]/g, '_')}`)
});
const upload = multer({ storage });

// --- ROUTES ---

server.get('/api/health', (req, res) => {
    res.json({ status: 'OK', jobs: Object.keys(jobInstances).length });
});

server.post('/api/upload', upload.array('files'), (req, res) => {
    if (!req.files) return res.status(400).json({ error: 'No files' });
    const filePaths = req.files.map(f => f.path);
    res.json({ success: true, filePaths });
});

// 1. START GENERATION
server.post('/api/video/generate', async (req, res) => {
    try {
        const { topic, sourceFilePaths = [], depth = 'concise', userId } = req.body;
        if (!topic) return res.status(400).json({ error: 'Topic required' });

        const jobId = `job_${Date.now()}`;
        const initialState = {
            jobId, topic, sourceFilePaths, depth,
            documents: [], curriculum: {}, scenes: [], audioFilePaths: [], finalVideoUrl: "",
            status: "starting", progress: "Initializing...",
            draftReady: false, scenePreviews: [], manimCodes: {},
            userId // Store userId for Cloud Sync
        };

        jobInstances[jobId] = { state: initialState };

        // Fire and Forget
        videoApp.invoke(initialState)
            .then(result => {
                if (jobInstances[jobId]) {
                    // Note: draftReady is set inside agent.js, but we double check here
                    jobInstances[jobId].state.draftReady = true;
                    jobInstances[jobId].state.status = 'draft_ready';
                    if (result.scenes) {
                        jobInstances[jobId].state.scenePreviews = result.scenes;
                    }
                }
            })
            .catch(err => {
                console.error(`Job ${jobId} Failed:`, err);
                if (jobInstances[jobId]) {
                    jobInstances[jobId].state.status = 'error';
                    jobInstances[jobId].state.progress = err.message;
                }
            });

        res.json({ success: true, jobId, message: 'Started' });
    } catch (error) {
        res.status(500).json({ error: error.message });
    }
});

// 2. STATUS POLLING (CRITICAL - ADDED BACK)
server.get('/api/video/status/:jobId', (req, res) => {
    const job = jobInstances[req.params.jobId];
    if (!job) return res.status(404).json({ error: 'Not found' });
    res.json({ success: true, ...job.state });
});

// 3. GET SCENES (For Dashboard)
server.get('/api/video/scenes/:jobId', (req, res) => {
    const job = jobInstances[req.params.jobId];
    if (!job) return res.status(404).json({ error: 'Job not found' });
    res.json({
        success: true,
        scenes: job.state.scenePreviews || [], // Ensure we send previews
        draftReady: job.state.draftReady || false,
        status: job.state.status
    });
});
// In server.js - Edit Scene Route
// In server.js - Optimized Edit Route
server.post('/api/video/edit-scene', async (req, res) => {
    try {
        const { jobId, sceneId, instruction, currentCode } = req.body;

        console.log(`🎬 Editing Scene ${sceneId} in Job ${jobId}`);
        console.log(`📝 Instruction: "${instruction}"`);

        // Validate inputs quickly
        if (!currentCode || !instruction) {
            return res.status(400).json({
                error: 'Missing required fields: code or instruction'
            });
        }

        const jobDir = path.join(__dirname, 'temp', 'jobs', jobId);

        // Import functions
        const { editManimCodeWithAI, renderIndividualScene } = await import('./agent.js');

        // Step 1: AI Code Editing (with timeout)
        console.log('🤖 Starting AI code editing...');
        const modifiedCode = await Promise.race([
            editManimCodeWithAI(currentCode, instruction),
            new Promise((_, reject) =>
                setTimeout(() => reject(new Error('AI editing timeout')), 45000)
            )
        ]);

        // Step 2: Render the modified scene (with timeout)
        console.log('🎬 Starting scene rendering...');
        const newVideoPath = await Promise.race([
            renderIndividualScene(jobId, sceneId, modifiedCode, jobDir),
            new Promise((_, reject) =>
                setTimeout(() => reject(new Error('Scene rendering timeout')), 60000)
            )
        ]);

        // Step 3: Update job state
        const job = jobInstances[jobId];
        const sceneIndex = job.state.scenes.findIndex(s => s.id === Number(sceneId));

        if (sceneIndex !== -1) {
            const videoFilename = path.basename(newVideoPath);
            job.state.scenes[sceneIndex].videoUrl = `/temp/jobs/${jobId}/${videoFilename}`;
            job.state.scenes[sceneIndex].slidePath = newVideoPath;
            job.state.scenes[sceneIndex].rawInnerCode = modifiedCode;
        }

        console.log(`✅ Scene ${sceneId} edited successfully`);
        res.json({
            success: true,
            newVideoUrl: `/temp/jobs/${jobId}/${path.basename(newVideoPath)}`,
            modifiedCode: modifiedCode
        });

    } catch (error) {
        console.error('Scene editing failed:', error.message);
        res.status(500).json({
            error: `Editing failed: ${error.message}`,
            suggestion: 'Try a simpler edit instruction or wait a moment'
        });
    }
});
// // 4. EDIT SCENE
// server.post('/api/video/edit-scene', async (req, res) => {
//     try {
//         const { jobId, sceneId, instruction, currentCode } = req.body;
//         const job = jobInstances[jobId];
//         if (!job) return res.status(404).json({ error: 'Job not found' });

//         const { editManimCodeWithAI, renderIndividualScene } = await import('./agent.js');
//         const modifiedCode = await editManimCodeWithAI(currentCode, instruction);

//         const jobDir = path.join(__dirname, 'temp', 'jobs', jobId);
//         const newVideoPath = await renderIndividualScene(jobId, sceneId, modifiedCode, jobDir);

//         // Update State
//         const sceneIndex = job.state.scenes.findIndex(s => s.id === sceneId);
//         if (sceneIndex !== -1) {
//             job.state.scenes[sceneIndex].slidePath = newVideoPath;
//             job.state.scenes[sceneIndex].manimCode = modifiedCode;
//             // Update for frontend preview
//             job.state.scenePreviews[sceneIndex].videoUrl = `/temp/jobs/${jobId}/${path.basename(newVideoPath)}`;
//         }

//         res.json({ success: true, newVideoUrl: `/temp/jobs/${jobId}/${path.basename(newVideoPath)}`, modifiedCode });
//     } catch (error) {
//         res.status(500).json({ error: error.message });
//     }
// });

// 5. REGENERATE NARRATION
server.post('/api/video/regenerate-narration', async (req, res) => {
    try {
        const { jobId, sceneId, objective } = req.body;
        const job = jobInstances[jobId];
        if (!job) return res.status(404).json({ error: 'Job not found' });

        const { callTextApiModel, generateProfessionalAudio } = await import('./agent.js');
        const newNarration = await callTextApiModel(`Write narration for: "${objective}"`);
        const ttsResult = await generateProfessionalAudio(newNarration, sceneId);

        const jobDir = path.join(__dirname, 'temp', 'jobs', jobId);
        const newAudioPath = path.join(jobDir, `updated_audio_${sceneId}.mp3`);
        await fs.writeFile(newAudioPath, Buffer.from(ttsResult.audioContent, 'base64'));

        const sceneIndex = job.state.scenes.findIndex(s => s.id === sceneId);
        if (sceneIndex !== -1) {
            job.state.scenes[sceneIndex].narration = newNarration;
            job.state.scenes[sceneIndex].audioPath = newAudioPath;
            // Update preview
            job.state.scenePreviews[sceneIndex].narration = newNarration;
        }

        res.json({ success: true, newNarration });
    } catch (error) {
        res.status(500).json({ error: error.message });
    }
});

// 6. FINALIZE
server.post('/api/video/finalize', async (req, res) => {
    try {
        const { jobId } = req.body;
        const job = jobInstances[jobId];
        if (!job) return res.status(404).json({ error: 'Job not found' });

        console.log(`[${jobId}] 🎥 Finalizing video compilation...`);
        const { compileVideoNode } = await import('./agent.js');
        const result = await compileVideoNode(job.state);

        res.json({ success: true, finalVideoUrl: result.finalVideoUrl });
    } catch (error) {
        res.status(500).json({ error: error.message });
    }
});

server.listen(PORT, () => {
    console.log(`🚀 Intelligent Video Engine running on http://localhost:${PORT}`);
});