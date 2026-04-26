
const searchInput = document.getElementById("searchInput");

if (searchInput) {
    searchInput.addEventListener("keyup", function () {
        const filter = searchInput.value.toLowerCase();
        const rows = document.querySelectorAll("tbody tr");

        rows.forEach(row => {
            const text = row.textContent.toLowerCase();
            row.style.display = text.includes(filter) ? "" : "none";
        });
    });
}

function resetTable() {
    document.getElementById("searchInput").value = "";
    const rows = document.querySelectorAll("tbody tr");

    rows.forEach(row => {
        row.style.display = "";
    });
}

function printTable() {
    window.print();
}

// Fonctions pour l'emploi du temps
document.addEventListener('DOMContentLoaded', function() {
    // Animation d'entrée pour le tableau
    const table = document.querySelector('.timetable-table');
    if (table) {
        table.style.opacity = '0';
        table.style.transform = 'translateY(20px)';
        setTimeout(() => {
            table.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
            table.style.opacity = '1';
            table.style.transform = 'translateY(0)';
        }, 200);
    }

    // Validation du formulaire côté client
    const addSessionForm = document.getElementById('addSessionForm');
    if (addSessionForm) {
        addSessionForm.addEventListener('submit', function(e) {
            const heureDebut = document.getElementById('id_heure_debut').value;
            const heureFin = document.getElementById('id_heure_fin').value;

            if (heureDebut && heureFin && heureDebut >= heureFin) {
                e.preventDefault();
                alert('L\'heure de début doit être avant l\'heure de fin.');
                return false;
            }
        });
    }

    // Effet hover amélioré pour les séances
    const sessions = document.querySelectorAll('.session-item');
    sessions.forEach(session => {
        session.addEventListener('mouseenter', function() {
            this.style.transform = 'scale(1.05) rotate(1deg)';
        });
        session.addEventListener('mouseleave', function() {
            this.style.transform = 'scale(1) rotate(0deg)';
        });
    });

    // Animation pour les messages d'alerte
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        alert.style.animation = 'slideIn 0.5s ease-out';
    });
});

// Animation CSS pour les alertes
const style = document.createElement('style');
style.textContent = `
@keyframes slideIn {
    from {
        opacity: 0;
        transform: translateY(-20px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}
`;
document.head.appendChild(style);