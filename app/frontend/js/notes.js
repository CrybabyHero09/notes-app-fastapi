const API = {
    fetchNotes() {
        return apiRequest("/notes");
    },

    createNote(data) {
        return apiRequest("/notes/", "POST", data);
    },

    deleteNote(id) {
        return apiRequest(`/notes/${id}`, "DELETE");
    },

    uploadFile(noteId, file) {
        const formData = new FormData();
        formData.append("file", file);
        return apiRequest(`/notes/${noteId}/upload`, "POST", formData, true);
    }
};

const NotesApp = {
    notes: [],

    init() {
        if (!localStorage.getItem("token")) {
            window.location.href = "index.html";
            return;
        }

        this.bindEvents();
        this.loadNotes();
    },

    bindEvents() {
        const form = document.getElementById("create-note-form");
        const searchInput = document.getElementById("search-input");

        if (searchInput) {
    searchInput.addEventListener("input", (e) => {
        const value = e.target.value;
        this.loadNotes({ search: value });
    });
}

        form.addEventListener("submit", (e) => {
            e.preventDefault();

            const formData = new FormData(form);
            const data = {
                title: formData.get("title"),
                content: formData.get("content")
            };

            this.handleCreate(data);
            form.reset();
        });

        document.addEventListener("click", (e) => {
            const card = e.target.closest("[data-note-id]");
            if (!card) return;

            const id = card.dataset.noteId;

            if (e.target.closest('[data-action="delete"]')) {
                this.handleDelete(id);
            }

            if (e.target.closest('[data-action="upload"]')) {
                const fileInput = card.querySelector("input[type='file']");
                const file = fileInput.files[0];

                if (!file) return alert("Select file first");

                this.handleUpload(id, file);
            }
        });
    },

    async loadNotes(filters = {}) {
        try {
            this.notes = await API.fetchNotes(filters);
            this.renderNotes();
        } catch (err) {
            alert(err.message);
        }
    },

    renderNotes() {
        const container = document.getElementById("notes-container");
        container.innerHTML = "";

        this.notes.forEach(note => {
            const div = document.createElement("div");
            div.dataset.noteId = note.id;
            div.className = "bg-white rounded-xl p-6 shadow";

            div.innerHTML = `
                <h3>${note.title}</h3>
                <p>${note.content || ""}</p>

                ${
                    note.file_path
                    ? `<a href="http://127.0.0.1:8000/${note.file_path}" target="_blank">View File</a>`
                    : ""
                }

                <input type="file" />
                <button data-action="upload">Upload</button>
                <button data-action="delete">Delete</button>
            `;

            container.appendChild(div);
        });
    },

    async handleCreate(data) {
        await API.createNote(data);
        this.loadNotes();
    },

    async handleDelete(id) {
        await API.deleteNote(id);
        this.loadNotes();
    },

    async handleUpload(id, file) {
        await API.uploadFile(id, file);
        this.loadNotes();
    }
};

document.addEventListener("DOMContentLoaded", () => NotesApp.init());

const logoutBtn = document.getElementById("logout-btn");

if (logoutBtn) {
    logoutBtn.addEventListener("click", () => {
        localStorage.removeItem("token");
        window.location.href = "index.html";
    });
}

// Logout
document.addEventListener("DOMContentLoaded", () => {
    const logoutBtn = document.getElementById("logout-btn");

    if (logoutBtn) {
        logoutBtn.addEventListener("click", () => {
            localStorage.removeItem("token");
            window.location.href = "index.html";
        });
    }
});