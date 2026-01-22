
import fs from 'fs/promises';
import path from 'path';
import { fileURLToPath } from 'url';
import pdfParse from 'pdf-parse';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

async function testPdfParsing() {
    // Pick one of the uploaded files
    const pdfPath = path.join(__dirname, 'temp/uploads/1766723470204-2412.19437v2.pdf');

    console.log(`Testing PDF parsing for: ${pdfPath}`);

    try {
        const dataBuffer = await fs.readFile(pdfPath);

        // Suppress "TT: undefined function" warnings from pdf.js
        const originalWarn = console.warn;
        const originalLog = console.log;

        console.warn = (...args) => {
            if (args[0] && typeof args[0] === 'string' && args[0].includes('TT:')) return;
            originalWarn.apply(console, args);
        };

        console.log = (...args) => {
            if (args[0] && typeof args[0] === 'string' && (args[0].includes('Warning: TT:') || args[0].includes('TT:'))) return;
            originalLog.apply(console, args);
        };

        const data = await pdfParse(dataBuffer);

        console.warn = originalWarn;
        console.log = originalLog;

        const cleanText = data.text.replace(/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F-\x9F\uE000-\uF8FF]/g, "");

        console.log(`✅ Success! Parsed ${data.text.length} characters.`);
        console.log("--- START OF TEXT ---");
        console.log(cleanText.substring(0, 500)); // Print first 500 chars
        console.log("--- END OF TEXT ---");

    } catch (error) {
        console.error("❌ PDF Parsing Failed:", error);
    }
}

testPdfParsing();
