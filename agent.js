console.log("--- CAREERBUILDAI ENGINE v20.7 (Parallel Rendering) ---");

import fs from 'fs/promises';
import { existsSync } from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import fetch from 'node-fetch';
import ffmpeg from 'fluent-ffmpeg';
import { exec } from 'child_process';
import { promisify } from 'util';
import { StateGraph, END, Annotation } from "@langchain/langgraph";
import pdfParse from 'pdf-parse';
import pLimit from 'p-limit'; // NEW: Concurrency Control
import { db, bucket } from './cloud.js'; // Cloud Storage


const execAsync = promisify(exec);
const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

// --- CONFIGURATION ---
const GOOGLE_API_KEY = "AIzaSyDfmQAn7N4mJgopbWlv_JC9BTJHUhwYOik";
const TEXT_API_URL = `https://generativelanguage.googleapis.com/v1beta/models/gemini-3-pro-preview:generateContent?key=${GOOGLE_API_KEY}`;
const TTS_API_URL = `https://texttospeech.googleapis.com/v1/text:synthesize?key=${GOOGLE_API_KEY}`;

// PATHS
const MANIM_SCRIPT_PATH = path.join(__dirname, 'manim_render_service.py');
const PYTHON_EXECUTABLE = '/usr/bin/python3';

// HIGH-QUALITY SETTINGS
const HIGH_QUALITY_CONFIG = {
    rendering: { quality: "-qm" }, // 1080p
    video: { codec: "libx264", preset: "medium", crf: 18 }
};

// --- STATE MANAGEMENT ---
export const jobInstances = {};

// --- TEMPLATES (No Headers) ---
const PROFESSIONAL_SCENE_TEMPLATES = {
    educational: `
from manim import *
import numpy as np
import random
import math

# Optional imports (will work if installed)
try:
    from manim_physics import *
except ImportError:
    pass
try:
    from manim_ml.neural_network import NeuralNetwork, FeedForwardLayer
except ImportError:
    pass

class MyScene(ThreeDScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # --- PREMIUM STYLE CONFIG ---
        self.camera.background_color = "#0f172a" # Dark Slate (SaaS Look)
        Text.set_default(font="Arial", color=WHITE) # Sans-Serif Default
        
        # Style Constants (Available to AI)
        PRIMARY = "#3b82f6"   # Vibrant Blue
        SECONDARY = "#10b981" # Emerald Green
        ACCENT = "#8b5cf6"    # Violet
        TEXT_COLOR = "#f8fafc" # Off-white

        
        # Main Content
        \${CONTENT}
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = \${DURATION}
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
`
};

// --- HELPERS ---

async function getAudioDuration(filePath) {
    return new Promise((resolve, reject) => {
        ffmpeg.ffprobe(filePath, (err, metadata) => {
            if (err) return reject(err);
            resolve(metadata.format.duration);
        });
    });
}



async function uploadToCloud(localPath, userId, topic, jobId) {
    if (!bucket || !db) return null;

    try {
        const destFileName = `videos/${userId}/${jobId}.mp4`;
        console.log(`[${jobId}] ☁️ Uploading to GCS: ${destFileName}`);

        await bucket.upload(localPath, {
            destination: destFileName,
            metadata: { contentType: 'video/mp4' }
        });

        // Generate Signed URL (7 days)
        const file = bucket.file(destFileName);
        const [url] = await file.getSignedUrl({
            action: 'read',
            expires: Date.now() + 7 * 24 * 60 * 60 * 1000
        });

        console.log(`[${jobId}] 💾 Saving to Firestore`);
        await db.collection('videos').add({
            userId,
            jobId,
            title: topic,
            url,
            createdAt: new Date(), // Server timestamp ideally, but Date is fine
            status: 'completed'
        });

        return url;
    } catch (e) {
        console.error(`[${jobId}] ❌ Cloud Upload Failed:`, e.message);
        return null;
    }
}

// 1. Robust Code Cleaner & Linter

function lintManimCode(code) {
    if (!code) return "";

    let linted = code;

    // Common Hallucinations Fixes
    linted = linted.replace(/\bBOTTOM\b/g, "DOWN");
    linted = linted.replace(/\bTOP\b/g, "UP");
    linted = linted.replace(/\bTRUE\b/g, "True");
    linted = linted.replace(/\bFALSE\b/g, "False");
    linted = linted.replace(/\.darker\(.*?\)/g, ""); // Remove invalid color method
    linted = linted.replace(/BackgroundRect/g, "SurroundingRectangle"); // Better alternative if missing
    linted = linted.replace(/AlwaysRedraw/g, "VGroup"); // Fallback if missing
    linted = linted.replace(/ease_in_out_[a-z]+/g, "smooth"); // Replate bad rate funcs
    linted = linted.replace(/self\.camera\.frame\./g, "# self.camera.frame."); // Disable frame in 3D

    // Fix common method casing
    linted = linted.replace(/\.ShowCreation\(/g, ".Create("); // Old Manim syntax

    // UNICODE MATH FIXES (REMOVED FOR DOCKER)
    // linted = linted.replace(/\\int/g, "∫");

    // COLOR SANITIZER
    linted = linted.replace(/color\s*=\s*WOOD\b/g, 'color="#8B4513"');
    linted = linted.replace(/color\s*=\s*BROWN\b/g, 'color="#A52A2A"');

    // RATE FUNCTION SANITIZER (Hotfix)
    linted = linted.replace(/rate_func\s*=\s*ease_out_sine\b/g, 'rate_func=smooth');
    linted = linted.replace(/rate_func\s*=\s*ease_in_out_back\b/g, 'rate_func=smooth');

    return linted;
}

function cleanAndIndentCode(rawCode) {
    if (!rawCode) return "";

    // Strip Markdown
    let clean = rawCode.replace(/```python/g, "").replace(/```/g, "").replace(/`/g, "").trim();

    // LINTING STEP
    clean = lintManimCode(clean);

    // Strip Imports & Class Definitions
    clean = clean.replace(/class\s+\w+\(.*?\):/g, "")
        .replace(/def\s+construct\(self\):/g, "")
        .replace(/from manim import.*/g, "")
        .replace(/import .*/g, "");

    const lines = clean.split('\n');
    const indentedLines = [];

    // Detect base indent
    let baseIndent = -1;
    for (const line of lines) {
        const trimmed = line.trim();
        if (trimmed.length === 0) continue;
        const current = line.search(/\S/);
        if (baseIndent === -1 || current < baseIndent) baseIndent = current;
    }
    if (baseIndent === -1) baseIndent = 0;

    // Detect if code is wrapped in 'class X:' but indentation is 0
    let needsIndentFix = false;
    if (clean.includes("def construct(self):") && clean.search(/def construct/m) === 0) {
        needsIndentFix = true;
    }

    // Re-indent with 8 spaces
    // Re-indent with 8 spaces
    for (const line of lines) {
        const trimmedLine = line.trim();
        if (!trimmedLine || trimmedLine.startsWith("from manim") || trimmedLine.startsWith("import")) continue;

        let dedented = line.substring(baseIndent);
        if (needsIndentFix) dedented = line; // Already 0-indexed, just take it

        indentedLines.push(`        ${dedented}`);
    }

    // Validation fallback
    const finalCode = indentedLines.join('\n');
    if (!finalCode.includes("self.play") && !finalCode.includes("self.add")) {
        return createGuaranteedFallbackCode("Fallback");
    }

    return finalCode;
}

// 2. Guaranteed Fallback Code (No LaTeX)
function createGuaranteedFallbackCode(objectiveText) {
    const safeTitle = objectiveText.substring(0, 25).replace(/"/g, '');
    return `        # Guaranteed Fallback
        title = Text("${safeTitle}", font_size=36, color=BLUE)
        title.to_edge(UP)
        circle = Circle(radius=1.5, color=BLUE, fill_opacity=0.3)
        square = Square(side_length=2.5, color=GREEN, fill_opacity=0.3)
        self.play(Write(title), Create(circle))
        self.play(Transform(circle, square))
        # self.wait() is handled by the template now
        self.play(FadeOut(title), FadeOut(circle))`;
}

// 3. API Calls
async function callTextApiModel(prompt) {
    const payload = {
        contents: [{ parts: [{ text: prompt }] }],
        safetySettings: [
            { category: "HARM_CATEGORY_HARASSMENT", threshold: "BLOCK_NONE" },
            { category: "HARM_CATEGORY_HATE_SPEECH", threshold: "BLOCK_NONE" },
            { category: "HARM_CATEGORY_SEXUALLY_EXPLICIT", threshold: "BLOCK_NONE" },
            { category: "HARM_CATEGORY_DANGEROUS_CONTENT", threshold: "BLOCK_NONE" }
        ],
        generationConfig: { temperature: 0.7, maxOutputTokens: 8192 }
    };

    try {
        const response = await fetch(TEXT_API_URL, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });
        const data = await response.json();
        return data.candidates?.[0]?.content?.parts?.[0]?.text || "";
    } catch (e) {
        console.error("Text API Error:", e.message);
        return "";
    }
}

async function callTtsApi(ssmlPayload) {
    const response = await fetch(TTS_API_URL, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(ssmlPayload)
    });
    if (!response.ok) throw new Error(`TTS API failed: ${response.status}`);
    return response.json();
}

function textToSsml(text) {
    return `<speak>${text.replace(/[&<>"']/g, '')}</speak>`;
}

function extractJsonFromResponse(response) {
    const match = response.match(/\{[\s\S]*\}/);
    try { return match ? JSON.parse(match[0]) : null; } catch (e) { return null; }
}

// --- EMERGENCY FALLBACK SYSTEM ---
async function createEmergencyFallbackScene(jobId, jobDir, sceneId, objective, scenes) {
    try {
        console.log(`[${jobId}] 🛠️ Creating emergency fallback scene ${sceneId}...`);
        const objectiveText = typeof objective === 'string' ? objective : String(objective || 'Educational Content');

        const fallbackCode = `
from manim import *
class MyScene(Scene):
    def construct(self):
        title = Text("${objectiveText.substring(0, 30)}", font_size=36, color=BLUE)
        title.to_edge(UP)
        circle = Circle(radius=1.5, color=BLUE, fill_opacity=0.3)
        square = Square(side_length=2, color=GREEN, fill_opacity=0.3)
        self.play(Write(title))
        self.play(Create(circle))
        self.play(Transform(circle, square))
        self.wait(2) # Fallback wait
        explanation = Text("Educational Content", font_size=24)
        explanation.next_to(square, DOWN)
        self.play(Write(explanation))
        self.wait(2)
        self.play(FadeOut(title), FadeOut(square), FadeOut(explanation))
`;

        const pythonFilePath = path.join(jobDir, `emergency_scene_${sceneId}.py`);
        await fs.writeFile(pythonFilePath, fallbackCode);

        const command = `${PYTHON_EXECUTABLE} "${MANIM_SCRIPT_PATH}" "${pythonFilePath}" "${jobDir}" "-ql"`;
        const { stdout } = await execAsync(command, { timeout: 60000 });

        const match = stdout.match(/SUCCESS_PATH:(.*)/);
        if (match) {
            scenes.push({
                id: sceneId,
                title: `Emergency Scene ${sceneId}`,
                slo: objectiveText,
                narration: `Explanation of ${objectiveText}`,
                slidePath: match[1].trim(),
                durationSec: 8,
                rawInnerCode: fallbackCode,
                style: "educational"
            });
            console.log(`[${jobId}] ✅ Emergency Fallback Scene ${sceneId} Created`);
        }
    } catch (error) {
        console.error(`[${jobId}] ❌ Emergency fallback scene failed:`, error.message);
    }
}

async function createFinalEmergencyScene(jobId, jobDir, scenes) {
    const emergencyObjective = "Introduction to Topic";
    await createEmergencyFallbackScene(jobId, jobDir, 1, emergencyObjective, scenes);
}

// --- MEDIA GENERATION HELPERS ---
async function createAnimatedSegment(slidePath, audioPath, outputPath, duration) {
    return new Promise((resolve, reject) => {
        console.log(`🎬 Merging video + audio: ${path.basename(slidePath)} + ${path.basename(audioPath)}`);

        ffmpeg()
            .input(slidePath)
            .input(audioPath)
            .outputOptions([
                '-c:v', 'libx264',     // Re-encode video
                '-c:a', 'aac',         // Encode audio
                '-y',                  // Overwrite
                '-movflags', '+faststart',
                // CRITICAL FIX: Hold last frame (tpad) and cut at audio end (-shortest)
                '-vf', 'tpad=stop_mode=clone:stop_duration=60',
                '-shortest',
                // Add 0.5s silence at start and end of audio stream for smooth transitions
                '-filter_complex', '[1:a]adelay=500|500,apad=pad_len=22050[a]',
                '-map', '0:v',
                '-map', '[a]'
            ])
            .on('start', (commandLine) => {
                console.log('🔧 FFmpeg processing started: ' + commandLine);
            })
            .on('progress', (progress) => {
                if (progress.percent) {
                    // console.log(`📊 Merging progress: ${Math.round(progress.percent)}%`);
                }
            })
            .on('end', () => {
                console.log(`✅ Segment created: ${path.basename(outputPath)}`);
                resolve();
            })
            .on('error', (err) => {
                console.error(`❌ Segment creation failed:`, err.message);
                // Fallback to simple merge if complex filter fails
                ffmpeg()
                    .input(slidePath)
                    .input(audioPath)
                    .outputOptions(['-c:v', 'libx264', '-c:a', 'aac', '-y'])
                    .save(outputPath)
                    .on('end', resolve)
                    .on('error', reject);
            })
            .save(outputPath);
    });
}

// ==========================================
// 🚀 EXPORTED INTERACTIVE FUNCTIONS
// ==========================================

// 1. ROBUST AI CODE EDITOR
export async function editManimCodeWithAI(existingCode, userInstruction) {
    console.log(`🤖 AI Editing Code: "${userInstruction}"`);

    if (!existingCode) {
        console.error('❌ existingCode is undefined or null!');
        throw new Error('No code provided for editing. Please try regenerating the scene.');
    }
    const cleanInput = existingCode.split('\n').map(l => l.trim()).join('\n');

    const editPrompt = `You are a Manim Python Code Editor.

CURRENT CODE:
${cleanInput}

USER INSTRUCTION: "${userInstruction}"

CRITICAL RULES - READ CAREFULLY:
1. MODIFY the existing code to satisfy the instruction
2. PRESERVE 80% of the original animations and structure
3. ONLY change what's necessary to fulfill the instruction
4. ✅ USE MathTex for any mathematical expression
5. ⚠️ Use ONLY: Text, Circle, Square, Rectangle, Arrow, Line
6. ⚠️ Colors: BLUE, GREEN, YELLOW, RED, WHITE only
7. Keep animation duration similar (6-10 seconds)
8. Output ONLY the inner logic code (no class definitions)

MODIFIED CODE:`;

    try {
        const rawModified = await callTextApiModel(editPrompt);
        const safeRawCode = rawModified;
        const processedCode = cleanAndIndentCode(safeRawCode);

        if (!processedCode || processedCode.trim().length < 10) {
            console.warn("⚠️ AI returned empty code, using original");
            return existingCode;
        }

        console.log("✅ AI editing completed successfully");
        return processedCode;
    } catch (error) {
        console.error("❌ AI editing failed, returning original code");
        return existingCode;
    }
}

// 2. ROBUST SCENE RENDERER
// 2. ROBUST SCENE RENDERER (DOCKER + REPAIR)
export async function renderIndividualScene(jobId, sceneId, innerCode, jobDir) {
    console.log(`[${jobId}] 🔄 Re-rendering Scene ${sceneId} (Docker Mode)...`);

    const job = jobInstances[jobId];
    // Note: sceneId might now be "1_1", "1_2" etc.
    const scene = job.state.scenes.find(s => s.id === sceneId || s.id === Number(sceneId));
    const duration = scene ? scene.durationSec : 5;

    let attempts = 0;
    const MAX_RETRIES = 3;
    let currentCode = innerCode;

    while (attempts <= MAX_RETRIES) {
        attempts++;

        // A. CONSTRUCT FULL PYTHON SCRIPT
        const fullPythonCode = PROFESSIONAL_SCENE_TEMPLATES.educational
            .replace("${CONTENT}", currentCode)
            .replace("${DURATION}", duration);

        const pythonFileName = `scene_${sceneId}_v${attempts}.py`;
        const pythonFilePath = path.join(jobDir, pythonFileName);
        await fs.writeFile(pythonFilePath, fullPythonCode);

        try {
            // DELEGATE TO ROBUST PYTHON SERVICE
            console.log(`[${jobId}] 🚀 Invoking Manim Render Service (High Quality)...`);
            const renderCmd = `${PYTHON_EXECUTABLE} manim_render_service.py "${pythonFilePath}" "${jobDir}" "-qh" --docker`;
            const { stdout, stderr } = await execAsync(renderCmd, { timeout: 300000, maxBuffer: 1024 * 1024 * 10 });

            const match = stdout.match(/SUCCESS_PATH:(.*)/);
            if (match && match[1]) {
                const videoPath = match[1].trim();
                console.log(`[${jobId}] ✅ Scene ${sceneId} Rendered: ${videoPath}`);
                return videoPath;
            } else {
                // If service failed but didn't throw (unexpected), throw here
                throw new Error("Render Service failed. Logs:\n" + stdout + "\nError:\n" + stderr);
            }

            /* OLD LOGIC (Unreachable - Kept as backup)
            // B. LAYER 3: LOCAL STATIC VALIDATION
            // We run this locally because it's fast and we don't need Docker overhead for syntax checks
            // REPLACE WITH:
            try {
                const validateCmd = `${PYTHON_EXECUTABLE} validate_manim.py "${pythonFilePath}"`;
                const { stdout, stderr } = await execAsync(validateCmd);
                
                if (stderr && (stderr.includes('Error') || stderr.includes('Traceback'))) {
                    console.error(`[${jobId}] ⚠️ Validation warnings:`, stderr.substring(0, 500));
                }
            } catch (error) {
                console.error(`[${jobId}] ❌ Validation failed:`, error.message);
                if (error.stderr) console.error(`[${jobId}] 📝 Error details:`, error.stderr);
                throw error;
            }
            await execAsync(validateCmd); // Throws if exit code != 0
            
            // C. LAYER 6: DOCKER RENDER
            console.log(`[${jobId}] 🐳 Docker Rendering (Attempt ${attempts})...`);
            
            // Map Host Path -> Container Path
            const relativeScriptPath = path.relative(process.cwd(), pythonFilePath);
            const containerScriptPath = `/manim/${relativeScriptPath}`;
            
            // Command: Run Manim inside Docker (HIGH QUALITY, FULL LATEX)
            // manim -qh <script> MyScene
            const dockerCmd = `docker run --rm -v "${process.cwd()}":/manim manimcommunity/manim:v0.18.1 manim -qh "${containerScriptPath}" MyScene`;
            
            const { stdout, stderr } = await execAsync(dockerCmd, {
                timeout: 120000, // 2 mins max per scene
                maxBuffer: 1024 * 1024 * 10 // 10MB buffer for logs
            });
            
            // D. FIND OUTPUT VIDEO
            // Manim standard output: media/videos/scene_X_v1/480p15/MyScene.mp4
            // Since we mount root to /manim, the output appears in our local media/ folder.
            // We can parse stdout for "File ready at: ..." OR just find it.
            
            const match = stdout.match(/File ready at:\s+'?([^'\n]+)'?/);
            let videoPath = match ? match[1].trim() : null;
            
            if (videoPath && videoPath.startsWith('/manim')) {
                videoPath = videoPath.replace('/manim', process.cwd());
            }
            
            if (!videoPath || !existsSync(videoPath)) {
                // Fallback Search in media/videos/.../MyScene.mp4
                // This part is tricky because Manim output path depends on quality/scene name
                // But typically: media/videos/{python_file_name_no_ext}/480p15/MyScene.mp4
                const sceneNameDir = pythonFileName.replace('.py', '');
                const fallbackPath = path.join(process.cwd(), 'media', 'videos', sceneNameDir, '480p15', 'MyScene.mp4');
                if (existsSync(fallbackPath)) videoPath = fallbackPath;
            }
            
            if (!videoPath || !existsSync(videoPath)) {
                throw new Error("Manim finished but video file not found.");
            }
            
            console.log(`[${jobId}] ✅ Scene ${sceneId} Rendered: ${videoPath}`);
            return videoPath;
            */

        } catch (error) {
            console.error(`[${jobId}] ❌ Attempt ${attempts} Failed:`, error.message);
            if (error.stdout) console.log(`[${jobId}] 📄 Stdout:\n`, error.stdout.substring(0, 1000));
            if (error.stderr) console.error(`[${jobId}] 📄 Stderr:\n`, error.stderr.substring(0, 1000));

            // E. REPAIR LOOP (LAYER 5)
            if (attempts <= MAX_RETRIES) {
                console.log(`[${jobId}] 🔧 Auto-repairing code...`);
                // Extract useful error info (last 10 lines of stderr/stdout)
                const errorLog = (error.stderr || error.stdout || error.message).slice(-2000);

                // ENHANCED REPAIR PROMPT
                const repairPrompt = `The Manim Python code failed to render. Fix the error.

ERROR LOG:
${errorLog}

COMMON FIXES:
1. "NameError: name 'ease_out_back' is not defined" -> Use 'rate_func=rate_functions.ease_out_back' and ensure 'from manim.utils.rate_functions import *'.
2. "TypeError: ... argument 'color' ..." -> Check if you passed color to an object that doesn't accept it.
3. "LaTeX Error" -> Ensure you use raw strings r"..." for MathTex.

BROKEN CODE:
${currentCode}

INSTRUCTIONS:
1. Return ONLY the corrected inner code (no class/def).
2. Fix the specific error from the log.`;

                const repairedRaw = await callTextApiModel(repairPrompt);
                currentCode = cleanAndIndentCode(repairedRaw);
            } else {
                throw new Error(`Rendering failed after ${MAX_RETRIES} attempts: ${error.message}`);
            }
        }
    }
}

// 3. COMPILE FINAL VIDEO
export async function compileVideoNode(state) {
    const jobId = state.jobId;
    const job = jobInstances[jobId];
    if (!job) throw new Error(`Job ${jobId} not found`);

    const jobDir = path.join(__dirname, 'temp', 'jobs', jobId);
    const outputDir = path.join(__dirname, 'videos');
    await fs.mkdir(outputDir, { recursive: true });

    console.log(`[${jobId}] 🎥 FINAL COMPILATION: Creating video with audio`);
    const segments = [];

    try {
        const scenes = job.state.scenes || [];
        if (scenes.length === 0) {
            throw new Error("No scenes available for final compilation");
        }

        console.log(`[${jobId}] 📝 Processing ${scenes.length} scenes with audio...`);

        for (const scene of scenes) {
            if (!scene.slidePath) {
                console.warn(`[${jobId}] ⚠️ Scene ${scene.id} missing video, skipping`);
                continue;
            }

            try {
                try {
                    await fs.access(scene.slidePath);
                } catch {
                    console.warn(`[${jobId}] ⚠️ Scene ${scene.id} video file not found: ${scene.slidePath}`);
                    continue;
                }

                let audioPath = scene.audioPath;
                if (!audioPath || !existsSync(audioPath)) {
                    console.log(`[${jobId}] 🔊 Regenerating audio for scene ${scene.id}...`);
                    const ttsRes = await callTtsApi({
                        input: { ssml: textToSsml(scene.narration) },
                        voice: { languageCode: 'en-US', name: 'en-US-Standard-D' },
                        audioConfig: { audioEncoding: 'MP3' }
                    });
                    audioPath = path.join(jobDir, `audio_${scene.id}.mp3`);
                    await fs.writeFile(audioPath, Buffer.from(ttsRes.audioContent, 'base64'));
                }

                const segmentPath = path.join(jobDir, `final_${scene.id}.mp4`);
                console.log(`[${jobId}] 🎬 Merging scene ${scene.id} video + audio...`);

                await createAnimatedSegment(scene.slidePath, audioPath, segmentPath, scene.durationSec);

                try {
                    await fs.access(segmentPath);
                    segments.push(segmentPath);
                    console.log(`[${jobId}] ✅ Compiled scene ${scene.id} with audio`);
                } catch {
                    console.warn(`[${jobId}] ⚠️ Segment creation failed for scene ${scene.id}, using original video`);
                    segments.push(scene.slidePath);
                }

            } catch (error) {
                console.error(`[${jobId}] ❌ Scene ${scene.id} failed:`, error.message);
                segments.push(scene.slidePath);
            }
        }

        if (segments.length === 0) {
            throw new Error("No valid segments created for final video");
        }

        console.log(`[${jobId}] 🔗 Concatenating ${segments.length} segments...`);

        const finalPath = path.join(outputDir, `${jobId}.mp4`);

        if (segments.length === 1) {
            console.log(`[${jobId}] 📋 Single segment detected, copying file...`);
            await fs.copyFile(segments[0], finalPath);
        } else {
            const concatPath = path.join(jobDir, 'final_list.txt');
            const fileList = segments.map(f => `file '${f.replace(/\\/g, "/")}'`).join('\n');
            await fs.writeFile(concatPath, fileList);

            await new Promise((resolve, reject) => {
                ffmpeg()
                    .input(concatPath)
                    .inputOptions(['-f', 'concat', '-safe', '0'])
                    .outputOptions([
                        '-c', 'copy',
                        '-movflags', '+faststart'
                    ])
                    .on('start', (commandLine) => {
                        console.log(`[${jobId}] 🚀 Starting concatenation: ${commandLine}`);
                    })
                    .on('progress', (progress) => {
                        if (progress.percent) {
                            console.log(`[${jobId}] 📊 Finalizing: ${Math.round(progress.percent)}%`);
                        }
                    })
                    .on('end', () => {
                        console.log(`[${jobId}] ✅ Final video compiled successfully`);
                        resolve();
                    })
                    .on('error', (err) => {
                        console.error(`[${jobId}] ❌ FFmpeg concatenation error:`, err.message);
                        reject(new Error(`Video concatenation failed: ${err.message}`));
                    })
                    .save(finalPath);
            });
        }

        try {
            await fs.access(finalPath);
            const stats = await fs.stat(finalPath);
            console.log(`[${jobId}] ✅ Final video verified: ${stats.size} bytes`);
        } catch {
            throw new Error("Final video file was not created");
        }

        const finalVideoUrl = `/videos/${jobId}.mp4`;

        job.state.finalVideoUrl = finalVideoUrl;
        job.state.status = 'complete';
        job.state.draftReady = false;

        console.log(`[${jobId}] 🎉 FINAL VIDEO COMPLETE: ${finalVideoUrl}`);
        console.log(`[${jobId}] 📊 Video contains ${segments.length} scenes`);

        // CLOUD SYNC
        if (state.userId) {
            const cloudUrl = await uploadToCloud(finalPath, state.userId, state.topic, jobId);
            if (cloudUrl) {
                job.state.finalVideoUrl = cloudUrl; // Override local URL with Cloud URL
                console.log(`[${jobId}] 🌍 Cloud URL: ${cloudUrl}`);
            }
        }


        return { finalVideoUrl: job.state.finalVideoUrl };

    } catch (error) {
        console.error(`[${jobId}] ❌ Final compilation failed:`, error.message);
        job.state.status = 'error';
        job.state.progress = `Compilation failed: ${error.message}`;
        throw error;
    }
}

// ==========================================
// 🚀 GRAPH NODES (DRAFT GENERATION)
// ==========================================

const indexSourcesNode = async (state) => {
    const jobId = state.jobId || `job_${Date.now()}`;
    console.log(`[${jobId}] 📚 Indexing Sources`);

    let fullText = "";

    if (state.sourceFilePaths && state.sourceFilePaths.length > 0) {
        console.log(`[${jobId}] 📄 Processing ${state.sourceFilePaths.length} files...`);

        for (const filePath of state.sourceFilePaths) {
            try {
                if (filePath.toLowerCase().endsWith('.pdf')) {
                    const dataBuffer = await fs.readFile(filePath);
                    const data = await pdfParse(dataBuffer);
                    fullText += `\n\n--- FILE: ${path.basename(filePath)} ---\n${data.text}`;
                    console.log(`[${jobId}] ✅ Parsed PDF: ${path.basename(filePath)} (${data.text.length} chars)`);
                } else {
                    const text = await fs.readFile(filePath, 'utf-8');
                    fullText += `\n\n--- FILE: ${path.basename(filePath)} ---\n${text}`;
                }
            } catch (error) {
                console.error(`[${jobId}] ❌ Failed to read file ${filePath}:`, error.message);
            }
        }
    }

    let topic = state.topic;
    if ((!topic || topic === "Auto-Generated from Documents") && fullText) {
        console.log(`[${jobId}] 🧠 Auto-detecting topic from content...`);
        const topicPrompt = `Analyze the following text and extract the main scientific or educational topic in 5-10 words.
TEXT: ${fullText.substring(0, 5000)}...
TOPIC:`;
        topic = await callTextApiModel(topicPrompt);
        topic = topic.trim().replace(/['"]/g, "");
        console.log(`[${jobId}] 💡 Detected Topic: "${topic}"`);
    }

    if (!jobInstances[jobId]) {
        jobInstances[jobId] = {
            state: {
                ...state,
                jobId,
                topic,
                draftReady: false,
                scenes: [],
                documents: fullText ? [fullText] : []
            }
        };
    } else {
        jobInstances[jobId].state.documents = fullText ? [fullText] : [];
        jobInstances[jobId].state.topic = topic;
    }

    return {
        jobId,
        topic,
        documents: fullText ? [fullText] : [],
        depth: state.depth,
        status: 'creating_curriculum',
        progress: fullText ? `Processed files. Topic: ${topic}` : `Sources indexed`
    };
};

const createCurriculumNode = async (state) => {
    const jobId = state.jobId;
    console.log(`[${jobId}] 🎯 Creating Curriculum`);

    const context = state.documents && state.documents.length > 0
        ? `\n\nSOURCE MATERIAL:\n${state.documents[0].substring(0, 1000000)}...` // Increased to 1M chars
        : "";

    // DYNAMIC CURRICULUM SIZE
    let sloCount = "10-20";
    let depthInstruction = "Break the content into a comprehensive logical sequence.";

    if (state.depth === 'shorts') {
        sloCount = "1"; // Just one key concept for a short
        depthInstruction = "Create a high-energy, viral-style 'Short' or 'Reel'. Start with a Hook. Explain the core concept rapidly. Use analogies. Perfect for Instagram/TikTok.";
    } else if (state.depth === 'concise') {
        sloCount = "8-10"; // ROI: User requested 10-minute videos
        depthInstruction = "Create a comprehensive 10-minute compilation. Cover all key points in detail.";
    } else if (state.depth === 'indepth') {
        sloCount = "6-8";
        depthInstruction = "Go extremely deep. Cover every edge case, history, and detail.";
    }

    const prompt = `User Request: "${state.topic}"

STRICT SOURCE MATERIAL:
${context}

INSTRUCTIONS:
1. Analyze the User Request and the Source Material.
2. Create a video plan (set of scenes) that directly answers the User Request using ONLY the Source Material.
3. ${depthInstruction}
4. Break the content into exactly ${sloCount} distinct "Scenes" (or "Student Learning Objectives").
5. **NARRATIVE FLOW**: Ensure Scene 2 naturally follows Scene 1. Maintain a cohesive story.
6. Each SLO must be a specific part of the user's request (e.g. if biography, "Early Life", "Career at X", "Major Achievements").
7. Output JSON ONLY: { "objectives": ["Scene 1: Title", "Scene 2: Title", ...] }`;

    const raw = await callTextApiModel(prompt);
    const curriculum = extractJsonFromResponse(raw) || { objectives: ["Intro", "Core Concept", "Summary"] };

    console.log(`[${jobId}] 📋 Curriculum: ${curriculum.objectives.length} SLOs planned (${state.depth} mode).`);

    jobInstances[jobId].state = { ...state, curriculum };
    return { jobId, curriculum, depth: state.depth, status: 'creating_scenes', progress: `Curriculum created: ${curriculum.objectives.length} scenes` };
};

// --- PARALLEL SCENE GENERATION ---
const processClip = async (jobId, jobDir, objective, clip, context, scenes, sloIndex) => {
    const sceneId = `SLO_${sloIndex}_${clip.clip_number}`;

    try {
        // STEP 2: GENERATE AUDIO
        console.log(`[${jobId}] 🔊 Synthesizing audio for Scene ${sceneId}...`);
        const ttsRes = await callTtsApi({
            input: { ssml: textToSsml(clip.narration) },
            voice: { languageCode: 'en-US', name: 'en-US-Standard-D' },
            audioConfig: { audioEncoding: 'MP3' }
        });

        const audioPath = path.join(jobDir, `audio_${sceneId}.mp3`);
        await fs.writeFile(audioPath, Buffer.from(ttsRes.audioContent, 'base64'));

        // STEP 3: MEASURE DURATION
        const audioDuration = await getAudioDuration(audioPath);
        const sceneDuration = Math.max(7, audioDuration + 0.5); // Tight pacing
        console.log(`[${jobId}] ⏱️ Scene ${sceneId} Duration: ${audioDuration.toFixed(2)}s audio -> ${sceneDuration.toFixed(2)}s video`);

        // STEP 4: GENERATE MANIM CODE
        console.log(`[${jobId}] 🎨 Generating code for Scene ${sceneId}...`);
        const codePrompt = `Task: Write Manim Python code for scene: "${objective} - Part ${clip.clip_number}"

VISUAL PLAN:
${clip.visual_plan.join('\n')}

NARRATION:
"${clip.narration}"

MANIM CHEAT SHEET (STRICT RULES):
- Directions: UP, DOWN, LEFT, RIGHT, ORIGIN, UL, UR, DL, DR (NOT 'BOTTOM', 'TOP')
- Colors: BLUE, GREEN, YELLOW, RED, WHITE, GREY, BLACK, GOLD, TEAL, MAROON
- **Rate Functions**: USE 'linear' or 'smooth' ONLY. (Do NOT use ease_out_sine, ease_in_out_back).
- Shapes: Circle(), Square(), Rectangle(), Line(start, end), Arrow(start, end), NumberLine()
- Animations: FadeIn(), FadeOut(), Write(), Create(), ReplacementTransform(), Transform()
- Grouping: VGroup(obj1, obj2) - ALWAYS use VGroup for multiple objects

CHEMISTRY/BIOLOGY MODE:
- **Chemistry**: Use standard \`Circle\` or \`Sphere\` (if 3D) to represent atoms. Use \`Line\` for bonds.
- **Biology**: Use \`NeuralNetwork\` (manim-ml) for brain/neural topics.
- Use standard shapes (Circle/Ellipse) for cells.

LATEX MATH MODE (ENABLED):
- ✅ USE MathTex() for all equations!
- Format: MathTex(r"E = mc^2") or MathTex(r"\\frac{-b \\pm \\sqrt{b^2 - 4ac}}{2a}")
- Use raw strings r"..." to avoid escape issues.
- Supported: \\frac, \\int, \\sum, \\sqrt, \\vec, matrices.

STYLE GUIDE (3Blue1Brown):
- Use clean, geometric visualizations.
- Minimal text, focus on "Show, Don't Tell".
- Smooth transformations.
- Colors: BLUE, TEAL, GREEN, YELLOW.
- **NEW**: You MAY use 'manim_physics' or 'manim_chemistry' if relevant.

CRITICAL REQUIREMENTS:
- Inner logic only (no class definitions).
- The scene must fill approximately ${sceneDuration} seconds.
- **USE LATEX**: MathTex() is REQUIRED for all equations.
- ⚠️ NO LISTS IN TRANSFORMS: Use 'ReplacementTransform(a, VGroup(*list))'.
- ⚠️ NO UNPACKING ERRORS: When animating groups, ensure they are VGroups.
- Educational style with clear explanations.

YOUR CODE:`;

        let rawCode = await callTextApiModel(codePrompt);
        let safeRawCode = rawCode;
        let cleanCode = cleanAndIndentCode(safeRawCode);

        // STEP 5: SELF-HEALING RENDER LOOP
        let attempts = 0;
        let success = false;
        let videoPath = "";
        let fullCode = "";

        while (attempts < 3 && !success) {
            attempts++;

            fullCode = PROFESSIONAL_SCENE_TEMPLATES.educational
                .replace("${CONTENT}", cleanCode)
                .replace("${DURATION}", sceneDuration);

            const pyPath = path.join(jobDir, `scene_${sceneId}.py`);
            await fs.writeFile(pyPath, fullCode);

            await fs.writeFile(pyPath, fullCode);

            try {
                // UNIFIED PIPELINE (Docker + Validation)
                videoPath = await renderIndividualScene(jobId, sceneId, cleanCode, jobDir);
                success = true;

            } catch (e) {
                console.error(`[${jobId}] ⚠️ Attempt ${attempts} failed: ${e.message}`);

                // Note: renderIndividualScene already did self-repair (2 retries). 
                // If it threw here, it means even repair failed.
                // We could try one last "Nuclear Option" or just fail to fallback.

                // Let's try to remove MathTex entirely as a last resort if it failed 3 times in Docker?
                // For now, just let it fall through to Emergency Fallback.
            }
        }

        if (!success) {
            console.error(`[${jobId}] ❌ Scene ${sceneId} render failed, using fallback`);
            await createEmergencyFallbackScene(jobId, jobDir, sceneId, objective, scenes);
            return;
        }

        scenes.push({
            id: sceneId,
            slo: objective,
            title: `${objective} - Part ${clip.clip_number}`,
            code: fullCode,
            rawInnerCode: cleanCode,
            narration: clip.narration,
            audioPath,
            slidePath: videoPath,
            videoUrl: videoPath ? `/temp/jobs/${jobId}/${path.basename(videoPath)}` : null,
            durationSec: sceneDuration
        });
        console.log(`[${jobId}] ✅ Scene ${sceneId} Drafted`);

    } catch (error) {
        console.error(`[${jobId}] ❌ Scene ${sceneId} Failed:`, error.message);
        await createEmergencyFallbackScene(jobId, jobDir, sceneId, objective, scenes);
    }
};

const createScenesNode = async (state) => {
    const jobId = state.jobId;
    console.log(`[${jobId}] 🎬 Creating Manim Scenes (Parallel Multi-Clip Architecture)`);

    const jobDir = path.join(__dirname, 'temp', 'jobs', jobId);
    await fs.mkdir(jobDir, { recursive: true });

    const scenes = [];
    const objectives = state.curriculum?.objectives || ["Concept 1", "Concept 2", "Concept 3"];

    const context = state.documents && state.documents.length > 0
        ? state.documents[0].substring(0, 50000)
        : "";

    // CONCURRENCY LIMIT
    const limit = pLimit(16); // Render 16 scenes at once (User Request)

    for (let i = 0; i < objectives.length; i++) {
        const objective = objectives[i];
        console.log(`[${jobId}] 🧠 Planning clips for SLO ${i + 1}: "${objective}"...`);

        // DETERMINE SCENE COUNT BASED ON DEPTH
        let sceneTarget = "3–7 segments";
        let depthContext = "Standard detailed explanation.";

        if (state.depth === 'shorts') {
            sceneTarget = "1–2 segments";
            depthContext = "Create a viral 'Reel' style video. TONE: Beginner-Friendly, High Energy. Start with a Hook. Explain the core concept rapidly. Use analogies. No Jargon.";
        } else if (state.depth === 'indepth') {
            sceneTarget = "4–6 segments";
            depthContext = "Create an extremely detailed, university-level deep dive. TONE: Expert/Academic. Cover every nuance. Use precise terminology.";
        } else {
            depthContext = "TONE: Intermediate. Balanced and clear. Standard detailed explanation.";
        }

        // STEP 1: PLAN CLIPS USING THE ULTIMATE PROMPT
        const planPrompt = `📌 SYSTEM INSTRUCTION FOR GEMINI (Final)

You are the Visual Explanation Engine.
Your job is to turn a single Scene/SLO into detailed explanation clips based on the User Request and Source Material.

SLO: "${objective}"
USER REQUEST: "${state.topic}"
SOURCE MATERIAL (TRUTH):
${context.substring(0, 50000)}

DEPTH MODE: ${state.depth || 'concise'} (${depthContext})

IMPORTANT RULES
1. One SLO = multiple clips (${sceneTarget}).
2. **GROUNDING RULE**: Use ONLY information from the SOURCE MATERIAL. Do not make up facts.
3. If the user asks for a biography/resume, tell the story naturally using the provided dates and details.
4. NO SILENCE. Every second of the clip must have narration.
5. Narration must be 7–20 seconds per clip, never shorter.
6. **DURATION CONTROL**: For 'Shorts', create only 1 or 2 clips max. DO NOT create filler clips.

Output STRUCTURED JSON only:
{
  "clips": [
    {
      "clip_number": 1,
      "narration": "Explain this idea fully in 7–15 seconds...",
      "visual_plan": [
        "Describe the visuals conceptually",
        "No Python code",
        "Only what the scene should show"
      ],
      "estimated_duration": 12
    }
  ]
}`;

        const planRaw = await callTextApiModel(planPrompt);
        const plan = extractJsonFromResponse(planRaw);

        const clips = plan?.clips || [{
            clip_number: 1,
            narration: `Explanation of ${objective}`,
            visual_plan: [`Show ${objective}`]
        }];

        console.log(`[${jobId}] 📋 SLO ${i + 1} broken into ${clips.length} clips (${state.depth}). Queuing parallel renders...`);

        // PARALLEL EXECUTION
        // PARALLEL EXECUTION
        const tasks = clips.map(clip => limit(() => processClip(jobId, jobDir, objective, clip, context, scenes, i + 1)));
        await Promise.all(tasks);
    }

    if (scenes.length === 0) {
        console.warn(`[${jobId}] ⚠️ No scenes generated! Creating emergency content...`);
        await createFinalEmergencyScene(jobId, jobDir, scenes);
    }

    // Sort scenes by ID to maintain order
    scenes.sort((a, b) => a.id.localeCompare(b.id, undefined, { numeric: true }));

    jobInstances[jobId].state = { ...state, scenes };
    return { jobId, scenes, status: 'generating_audio', progress: `Created ${scenes.length} scenes` };
};

const generateAudioNode = async (state) => {
    const jobId = state.jobId;
    console.log(`[${jobId}] 🔊 Generating Draft Audio (Preview)`);

    jobInstances[jobId].state = {
        ...state,
        draftReady: true,
        status: 'draft_ready',
        scenePreviews: state.scenes
    };

    return {
        jobId,
        status: 'draft_ready',
        progress: `Draft Ready for Editing`,
        draftReady: true,
        scenePreviews: state.scenes
    };
};

// --- GRAPH BUILD ---
const StateAnnotation = Annotation.Root({
    jobId: Annotation(), topic: Annotation(), sourceFilePaths: Annotation(), documents: Annotation(),
    curriculum: Annotation(), scenes: Annotation(), audioFilePaths: Annotation(), finalVideoUrl: Annotation(),
    status: Annotation(), progress: Annotation(), quality: Annotation(), depth: Annotation(),
    status: Annotation(), progress: Annotation(), quality: Annotation(), depth: Annotation(),
    draftReady: Annotation(), scenePreviews: Annotation(), manimCodes: Annotation(), editHistory: Annotation(),
    userId: Annotation() // Cloud Sync
});

const workflow = new StateGraph(StateAnnotation);
workflow.addNode("index_sources", indexSourcesNode);
workflow.addNode("create_curriculum", createCurriculumNode);
workflow.addNode("create_scenes", createScenesNode);
workflow.addNode("generate_audio", generateAudioNode);

workflow.setEntryPoint("index_sources");
workflow.addEdge("index_sources", "create_curriculum");
workflow.addEdge("create_curriculum", "create_scenes");
workflow.addEdge("create_scenes", "generate_audio");
workflow.addEdge("generate_audio", END);

export const app = workflow.compile();

console.log("--- CAREERBUILDAI INTELLIGENT ENGINE READY (Interactive Mode) ---");
console.log("🎯 Features: Parallel Rendering (5x Speed) • No-LaTeX • Robust Editing • Audio Preserved");