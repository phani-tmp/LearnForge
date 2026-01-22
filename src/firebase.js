// Import the functions you need from the SDKs you need
import { initializeApp } from "firebase/app";
import { getAnalytics } from "firebase/analytics";
import { getAuth, GoogleAuthProvider } from "firebase/auth";
import { getFirestore } from "firebase/firestore";
// https://firebase.google.com/docs/web/setup#available-libraries

// Your web app's Firebase configuration
// For Firebase JS SDK v7.20.0 and later, measurementId is optional
const firebaseConfig = {
    apiKey: "AIzaSyCcla9l3-1Q3W48wyokM1DHk7NPs338Ifc",
    authDomain: "video-2338d.firebaseapp.com",
    projectId: "video-2338d",
    storageBucket: "video-2338d.firebasestorage.app",
    messagingSenderId: "404939196728",
    appId: "1:404939196728:web:644d0bab7cf512faf719cd",
    measurementId: "G-E1H5X8B64F"
};

// Initialize Firebase
const app = initializeApp(firebaseConfig);
const analytics = getAnalytics(app);

export const auth = getAuth(app);
export const db = getFirestore(app);
export const googleProvider = new GoogleAuthProvider();
