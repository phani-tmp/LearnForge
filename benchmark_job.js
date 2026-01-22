
import fetch from 'node-fetch';

const API_URL = "http://localhost:3001/api/video/generate";

async function runBenchmark() {
    console.log("🚀 Starting 10-Minute Video Benchmark...");
    console.log(`Target: ${API_URL}`);

    const payload = {
        topic: "The History of Calculus",
        depth: "concise",
        sourceFilePaths: [] // Pure AI generation to test full pipeline speed
    };

    try {
        const start = Date.now();
        const response = await fetch(API_URL, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });

        const data = await response.json();

        if (data.success) {
            console.log(`✅ Job Started: ${data.jobId}`);
            console.log(`⏳ Monitoring progress...`);

            // Poll for status
            let complete = false;
            while (!complete) {
                const statusRes = await fetch(`http://localhost:3001/api/video/status/${data.jobId}`);
                const statusData = await statusRes.json();

                if (statusData.status === 'complete') {
                    const duration = (Date.now() - start) / 1000;
                    console.log(`\n🎉 Job Complete!`);
                    console.log(`⏱️ Total Time: ${duration.toFixed(2)} seconds (${(duration / 60).toFixed(2)} mins)`);
                    console.log(`📹 Video URL: ${statusData.finalVideoUrl}`);
                    complete = true;
                } else if (statusData.status === 'error') {
                    console.error(`\n❌ Job Failed: ${statusData.progress}`);
                    complete = true;
                } else {
                    process.stdout.write('.');
                    await new Promise(r => setTimeout(r, 2000));
                }
            }
        } else {
            console.error("❌ Start Failed:", data);
        }

    } catch (e) {
        console.error("❌ Network Error:", e.message);
    }
}

runBenchmark();
