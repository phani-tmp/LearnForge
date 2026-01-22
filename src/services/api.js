

// import axios from 'axios';

// // Because we set up proxy in vite.config.js, we can just use /api
// const api = axios.create({
//   baseURL: '/api',
//   headers: { 'Content-Type': 'application/json' }
// });

// export const generateVideo = async (data) => {
//   return await api.post('/video/generate', data);
// };

// export const checkStatus = async (jobId) => {
//   return await api.get(`/video/status/${jobId}`);
// };

// export const uploadFiles = async (formData) => {
//   return await api.post('/upload', formData, {
//     headers: { 'Content-Type': 'multipart/form-data' }
//   });
// }; 

import axios from 'axios';

// Detect if we're in development mode
const isDevelopment = import.meta.env.DEV;
const BASE_URL = isDevelopment ? 'http://localhost:3001/api' : '/api';

const api = axios.create({
  baseURL: BASE_URL,
  headers: { 'Content-Type': 'application/json' },
  timeout: 30000, // Default timeout
});

export const generateVideo = async (data) => {
  return await api.post('/video/generate', data, {
    timeout: 300000, // 5 minutes for initial generation
  });
};

export const checkStatus = async (jobId) => {
  return await api.get(`/video/status/${jobId}`);
};

export const uploadFiles = async (formData) => {
  return await api.post('/upload', formData, {
    headers: { 'Content-Type': 'multipart/form-data' }
  });
};

// NEW INTELLIGENT EDITING ENDPOINTS
export const getScenePreviews = async (jobId) => {
  return await api.get(`/video/scenes/${jobId}`);
};

export const editScene = async (data) => {
  return await api.post('/video/edit-scene', data, {
    timeout: 120000, // 2 minutes timeout for editing
  });
};

export const regenerateNarration = async (data) => {
  return await api.post('/video/regenerate-narration', data, {
    timeout: 60000, // 1 minute for narration
  });
};

export const finalizeVideo = async (jobId) => {
  return await api.post('/video/finalize', { jobId }, {
    timeout: 300000, // 5 minutes for final compilation
  });
};