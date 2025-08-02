// interceptors will intercept any request that we will send and add correct headers so we don't have to manually write it a bunch of different times repetitively
import axios from "axios" // axios will help send network requests and in this context, it will check if we have an access token, and if we do, it will add to that request
import { ACCESS_TOKEN } from "./constants"

const api = axios.create({
    baseURL: import.meta.env.VITE_API_URL // this will import anything inside of environment variable file
})

api.interceptors.request.use(
    (config) => {
        const token = localStorage.getItem(ACCESS_TOKEN);
        if (token) {
            config.headers.Authorization = `Bearer ${token}`
        }
        return config
    },
    (error) => {
        return Promise.reject(error)
    }
)

export default api