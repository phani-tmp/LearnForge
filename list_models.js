
import fetch from 'node-fetch';

const GOOGLE_API_KEY = "AIzaSyDfmQAn7N4mJgopbWlv_JC9BTJHUhwYOik";
const API_URL = `https://generativelanguage.googleapis.com/v1beta/models?key=${GOOGLE_API_KEY}`;

async function listModels() {
    console.log("🔍 Querying available Gemini models...");
    try {
        const response = await fetch(API_URL);
        const data = await response.json();

        if (data.error) {
            console.error("❌ API Error:", JSON.stringify(data.error, null, 2));
            return;
        }

        if (!data.models) {
            console.log("⚠️ No models found in response.");
            return;
        }

        console.log(`✅ Found ${data.models.length} models:`);
        const names = data.models.map(m => m.name.replace('models/', ''));

        // Filter for "pro" or "gemini" 
        const relevant = names.filter(n => n.includes('gemini'));

        console.log("\n--- AVAILABLE GEMINI MODELS ---");
        relevant.forEach(name => console.log(`- ${name}`));
        console.log("-----------------------------\n");

    } catch (error) {
        console.error("❌ Network Error:", error.message);
    }
}

listModels();
