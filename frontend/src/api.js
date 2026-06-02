import axios from 'axios'

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ? import.meta.env.VITE_API_BASE_URL : 'http://127.0.0.1:5000'

const api = axios.create({
  baseURL: API_BASE_URL,
  withCredentials: true,
})

export const BASE_API_URL = API_BASE_URL
export default api
