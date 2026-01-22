
import { renderIndividualScene, jobInstances } from './agent.js';
import fs from 'fs';
import path from 'path';

async function testRender() {
    const jobId = "test_job_1";
    const sceneId = "1";
    const jobDir = path.join(process.cwd(), 'temp', 'jobs', jobId);

    // Ensure job dir exists
    if (!fs.existsSync(jobDir)) {
        fs.mkdirSync(jobDir, { recursive: true });
    }

    // Mock Job State
    jobInstances[jobId] = {
        state: {
            scenes: [{ id: sceneId, durationSec: 5 }]
        }
    };

    console.log("🧪 STARTING VERIFICATION TEST...");
    console.log("--------------------------------");

    // Test Scenario: LaTeX + High Quality
    const innerCode = `
        # LaTeX Test
        eq = MathTex(r"E = mc^2", font_size=96)
        eq.set_color(YELLOW)
        self.play(Write(eq))
        
        # Geometry Test
        circle = Circle()
        circle.surround(eq)
        self.play(Create(circle))
    `;

    try {
        const videoPath = await renderIndividualScene(jobId, sceneId, innerCode, jobDir);

        console.log("--------------------------------");
        if (videoPath && fs.existsSync(videoPath)) {
            console.log("✅ VERIFICATION SUCCESSFUL!");
            console.log("Video output:", videoPath);
        } else {
            console.error("❌ VERIFICATION FAILED: Video path returned but file missing.");
        }
    } catch (error) {
        console.error("❌ VERIFICATION CRASHED:", error);
    }
}

testRender();
