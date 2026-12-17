const BASE_URL = "http://127.0.0.1:8000";

// ---------- Token ----------
function saveToken(token) {
  localStorage.setItem("token", token);
}

function getToken() {
  return localStorage.getItem("token");
}

function logout() {
  localStorage.removeItem("token");
  alert("Logged out");
  window.location.href = "login.html";
}

function requireLogin() {
  const token = getToken();
  if (!token) {
    alert("Login required!");
    window.location.href = "login.html";
  }
}

// ---------- API ----------
async function apiGet(path, withAuth = false) {
  const headers = {};

  if (withAuth) {
    headers["Authorization"] = `Bearer ${getToken()}`;
  }

  return fetch(`${BASE_URL}${path}`, { method: "GET", headers });
}

async function apiPost(path, body, withAuth = false) {
  const headers = { "Content-Type": "application/json" };

  if (withAuth) {
    headers["Authorization"] = `Bearer ${getToken()}`;
  }

  return fetch(`${BASE_URL}${path}`, {
    method: "POST",
    headers,
    body: JSON.stringify(body),
  });
}

async function apiPatch(path, body, withAuth = false) {
  const headers = { "Content-Type": "application/json" };

  if (withAuth) {
    headers["Authorization"] = `Bearer ${getToken()}`;
  }

  return fetch(`${BASE_URL}${path}`, {
    method: "PATCH",
    headers,
    body: JSON.stringify(body),
  });
}
