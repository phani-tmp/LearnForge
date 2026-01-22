
import fetch from 'node-fetch';

const GOOGLE_API_KEY = "AIzaSyDfmQAn7N4mJgopbWlv_JC9BTJHUhwYOik";
const TTS_API_URL = `https://texttospeech.googleapis.com/v1/text:synthesize?key=${GOOGLE_API_KEY}`;

async function testTTS() {
    console.log("🔊 Testing Google Cloud TTS API...");

    const payload = {
        input: { text: "Hello, testing audio." },
        voice: { languageCode: "en-US", ssmlGender: "NEUTRAL" },
        audioConfig: { audioEncoding: "MP3" }
    };

    try {
        const response = await fetch(TTS_API_URL, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });

        const data = await response.json();

        if (data.error) {
            console.error("❌ TTS Error Code:", data.error.code);
            console.error("❌ Message:", data.error.message);
            console.error("❌ Status:", data.error.status);
        } else if (data.audioContent) {
            console.log("✅ Success! Audio content received.");
        } else {
            console.log("⚠️ Unknown response format:", JSON.stringify(data, null, 2));
        }

    } catch (error) {
        console.error("❌ Network Error:", error.message);
    }
}

testTTS();
