
import fetch from 'node-fetch';

// The NEW key found in agent.js
const GOOGLE_API_KEY = "AIzaSyBbDYszjUpoM5rbhIxhnZtyLgThB5fhWYk";
const TTS_API_URL = `https://texttospeech.googleapis.com/v1/text:synthesize?key=${GOOGLE_API_KEY}`;

async function testTTS() {
    console.log(`🔊 Testing TTS with NEW Key: ${GOOGLE_API_KEY.substring(0, 10)}...`);

    const payload = {
        input: { text: "Testing new key." },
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
            console.log("\n💡 DIAGNOSIS: The new key does not have Cloud Text-to-Speech API enabled.");
        } else if (data.audioContent) {
            console.log("✅ Success! Audio content received.");
        }

    } catch (error) {
        console.error("❌ Network Error:", error.message);
    }
}

testTTS();
