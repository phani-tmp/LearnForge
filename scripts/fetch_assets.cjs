
const fs = require('fs');
const path = require('path');
const https = require('https');

const ASSETS_DIR = path.join(__dirname, '../assets');

if (!fs.existsSync(ASSETS_DIR)) {
    fs.mkdirSync(ASSETS_DIR, { recursive: true });
}

const ICONS = {
    // TECH
    'cloud.svg': 'https://unpkg.com/lucide-static@latest/icons/cloud.svg',
    'server.svg': 'https://unpkg.com/lucide-static@latest/icons/server.svg',
    'database.svg': 'https://unpkg.com/lucide-static@latest/icons/database.svg',
    'cpu.svg': 'https://unpkg.com/lucide-static@latest/icons/cpu.svg',
    'code.svg': 'https://unpkg.com/lucide-static@latest/icons/code.svg',
    'laptop.svg': 'https://unpkg.com/lucide-static@latest/icons/laptop.svg',
    'smartphone.svg': 'https://unpkg.com/lucide-static@latest/icons/smartphone.svg',
    'wifi.svg': 'https://unpkg.com/lucide-static@latest/icons/wifi.svg',
    'lock.svg': 'https://unpkg.com/lucide-static@latest/icons/lock.svg',
    'shield.svg': 'https://unpkg.com/lucide-static@latest/icons/shield.svg',

    // AI / DATA
    'brain.svg': 'https://unpkg.com/lucide-static@latest/icons/brain.svg',
    'bot.svg': 'https://unpkg.com/lucide-static@latest/icons/bot.svg',
    'network.svg': 'https://unpkg.com/lucide-static@latest/icons/network.svg',
    'bar-chart.svg': 'https://unpkg.com/lucide-static@latest/icons/bar-chart-3.svg',
    'line-chart.svg': 'https://unpkg.com/lucide-static@latest/icons/line-chart.svg',
    'pie-chart.svg': 'https://unpkg.com/lucide-static@latest/icons/pie-chart.svg',

    // SCIENCE / EDUCATION
    'atom.svg': 'https://unpkg.com/lucide-static@latest/icons/atom.svg',
    'flask.svg': 'https://unpkg.com/lucide-static@latest/icons/flask-conical.svg',
    'microscope.svg': 'https://unpkg.com/lucide-static@latest/icons/microscope.svg',
    'dna.svg': 'https://unpkg.com/lucide-static@latest/icons/dna.svg',
    'book.svg': 'https://unpkg.com/lucide-static@latest/icons/book.svg',
    'graduation-cap.svg': 'https://unpkg.com/lucide-static@latest/icons/graduation-cap.svg',
    'lightbulb.svg': 'https://unpkg.com/lucide-static@latest/icons/lightbulb.svg',
    'rocket.svg': 'https://unpkg.com/lucide-static@latest/icons/rocket.svg',

    // BUSINESS / PEOPLE
    'user.svg': 'https://unpkg.com/lucide-static@latest/icons/user.svg',
    'users.svg': 'https://unpkg.com/lucide-static@latest/icons/users.svg',
    'briefcase.svg': 'https://unpkg.com/lucide-static@latest/icons/briefcase.svg',
    'money.svg': 'https://unpkg.com/lucide-static@latest/icons/banknote.svg',
    'target.svg': 'https://unpkg.com/lucide-static@latest/icons/target.svg',
    'globe.svg': 'https://unpkg.com/lucide-static@latest/icons/globe.svg',
    'clock.svg': 'https://unpkg.com/lucide-static@latest/icons/clock.svg',
    'calendar.svg': 'https://unpkg.com/lucide-static@latest/icons/calendar.svg',

    // UI / UTILS
    'check.svg': 'https://unpkg.com/lucide-static@latest/icons/check-circle-2.svg',
    'x.svg': 'https://unpkg.com/lucide-static@latest/icons/x-circle.svg',
    'alert.svg': 'https://unpkg.com/lucide-static@latest/icons/alert-triangle.svg',
    'search.svg': 'https://unpkg.com/lucide-static@latest/icons/search.svg',
    'settings.svg': 'https://unpkg.com/lucide-static@latest/icons/settings.svg',
    'home.svg': 'https://unpkg.com/lucide-static@latest/icons/home.svg'
};

const downloadFile = (url, dest) => {
    return new Promise((resolve, reject) => {
        const file = fs.createWriteStream(dest);
        https.get(url, (response) => {
            if (response.statusCode !== 200) {
                return reject(new Error(`Failed to get '${url}' (${response.statusCode})`));
            }
            response.pipe(file);
            file.on('finish', () => {
                file.close();
                console.log(`✅ Downloaded: ${path.basename(dest)}`);
                resolve();
            });
        }).on('error', (err) => {
            fs.unlink(dest, () => { });
            reject(err);
        });
    });
};

(async () => {
    console.log(`🚀 Starting Asset Download (${Object.keys(ICONS).length} icons)...`);
    let tasks = [];
    for (const [filename, url] of Object.entries(ICONS)) {
        tasks.push(downloadFile(url, path.join(ASSETS_DIR, filename)));
    }

    try {
        await Promise.all(tasks);
        console.log("🎉 All assets downloaded successfully!");
    } catch (err) {
        console.error("❌ Download failed:", err.message);
    }
})();
