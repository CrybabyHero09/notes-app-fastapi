const AuthService = {
   async login(email, password) {
    const data = await apiRequest("/auth/login", "POST", {
        email,
        password
    });

    if (!data.access_token) {
        throw new Error("Invalid credentials");
    }

    localStorage.setItem("token", data.access_token);

    return data;
},

    async register(email, password) {
        return await apiRequest("/auth/register", "POST", {
            email,
            password
        });
    }
};

// UI Handler
async function handleAuthSubmit(event) {
    event.preventDefault();

    const formData = new FormData(event.target);
    const mode = document.getElementById('auth-container').classList.contains('mode-login') ? 'login' : 'register';

    const email = formData.get('email');
    const password = formData.get('password');

    try {
        if (mode === 'login') {
            await AuthService.login(email, password);
            alert("Login successful!");
            window.location.href = "dashboard.html";
        } else {
            await AuthService.register(email, password);
            alert("Registered! Please login.");
        }
    } catch (err) {
        alert(err.message);
    }
}