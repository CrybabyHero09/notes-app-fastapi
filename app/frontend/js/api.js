const API_BASE = "http://127.0.0.1:8000";

async function apiRequest(endpoint, method = "GET", body = null, isForm = false) {
    const token = localStorage.getItem("token");

    const headers = {};
    if (!isForm) headers["Content-Type"] = "application/json";
    if (token) headers["Authorization"] = `Bearer ${token}`;

    const res = await fetch(API_BASE + endpoint, {
        method,
        headers,
        body: body ? (isForm ? body : JSON.stringify(body)) : null
    });

    const data = await res.json();

    if (!res.ok) {
        throw new Error(data.detail || data.error || "Error");
    }

    return data;
}