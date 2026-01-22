
import fetch from 'node-fetch';

const GOOGLE_API_KEY = "AIzaSyDfmQAn7N4mJgopbWlv_JC9BTJHUhwYOik";
const MODEL_NAME = "gemini-1.5-pro-latest";
const API_URL = `https://generativelanguage.googleapis.com/v1beta/models/${MODEL_NAME}:generateContent?key=${GOOGLE_API_KEY}`;

async function testModel() {
    console.log(`🧪 Testing Model: ${MODEL_NAME}`);

    const payload = {
        contents: [{ parts: [{ text: "Hello, are you working?" }] }]
    };

    try {
        const response = await fetch(API_URL, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });

        const data = await response.json();

        if (data.error) {
            console.error("❌ Model Error:", JSON.stringify(data.error, null, 2));
        } else if (data.candidates && data.candidates[0].content) {
            console.log("✅ Success! Response:", data.candidates[0].content.parts[0].text);
        } else {
            console.log("⚠️ Unknown Response:", JSON.stringify(data, null, 2));
        }

    } catch (error) {
        console.error("❌ Network Error:", error.message);
    }
}

testModel();
