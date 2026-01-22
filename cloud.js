import { initializeApp, applicationDefault } from 'firebase-admin/app';
import { getFirestore } from 'firebase-admin/firestore';
import { Storage } from '@google-cloud/storage';

let db = null;
let bucket = null;

try {
    // Only init if we think we might have credentials
    if (process.env.GOOGLE_APPLICATION_CREDENTIALS || process.env.GCP_PROJECT_ID) {
        initializeApp({
            credential: applicationDefault(),
            storageBucket: process.env.GCP_STORAGE_BUCKET || "placeholder-bucket"
        });
        db = getFirestore();
        const storage = new Storage();
        bucket = storage.bucket(process.env.GCP_STORAGE_BUCKET || "placeholder-bucket");
        console.log("✅ Cloud Services (Firebase/GCS) Initialized");
    } else {
        console.log("ℹ️  Running in Local Mode (Cloud Sync Disabled)");
    }
} catch (error) {
    console.warn(`⚠️  Cloud Init Warning: ${error.message}`);
}

export { db, bucket };
