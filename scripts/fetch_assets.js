
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const ASSETS_DIR = path.join(__dirname, '../assets');

if (!fs.existsSync(ASSETS_DIR)) {
    fs.mkdirSync(ASSETS_DIR, { recursive: true });
}

// Using unpkg specific version to avoid redirects if possible, or just standard URL
const BASE_URL = "https://unpkg.com/lucide-static@0.344.0/icons";

const ICONS = [
    'cloud', 'server', 'database', 'cpu', 'code', 'laptop', 'smartphone', 'wifi', 'lock', 'shield',
    'brain', 'bot', 'network', 'bar-chart-3', 'line-chart', 'pie-chart',
    'atom', 'flask-conical', 'microscope', 'dna', 'book', 'graduation-cap', 'lightbulb', 'rocket',
    'user', 'users', 'briefcase', 'banknote', 'target', 'globe', 'clock', 'calendar',
    'check-circle-2', 'x-circle', 'alert-triangle', 'search', 'settings', 'home'
];

async function downloadFile(name) {
    const url = `${BASE_URL}/${name}.svg`;
    // Rename some files for simpler usage (bar-chart-3 -> bar-chart)
    let saveName = name.replace('-3', '').replace('-conical', '').replace('-circle-2', '');
    const dest = path.join(ASSETS_DIR, `${saveName}.svg`);

    try {
        const response = await fetch(url);
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        const text = await response.text();
        fs.writeFileSync(dest, text);
        console.log(`✅ ${saveName}.svg`);
    } catch (err) {
        console.error(`❌ Failed ${name}: ${err.message}`);
    }
}

(async () => {
    console.log(`🚀 Downloading ${ICONS.length} icons from Lucide...`);
    await Promise.all(ICONS.map(downloadFile));
    console.log("🎉 Done!");
})();
