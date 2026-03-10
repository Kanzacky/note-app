document.addEventListener('DOMContentLoaded', () => {
    console.log('App ready!');

    const cards = document.querySelectorAll('.note-card');
    cards.forEach((card, index) => {
        card.style.animationDelay = `${index * 0.05}s`;
    });

    const input = document.querySelector('textarea');
    if (input) input.focus();

    // Search functionality
    const searchInput = document.getElementById('search-input');
    const noteGrid = document.querySelector('.notes-grid');
    const noteCards = document.querySelectorAll('.note-card');
    const noteCount = document.getElementById('note-count');

    if (searchInput) {
        searchInput.addEventListener('input', (e) => {
            const term = e.target.value.toLowerCase();
            let visibleCount = 0;

            noteCards.forEach(card => {
                const text = card.querySelector('.note-text').textContent.toLowerCase();
                if (text.includes(term)) {
                    card.style.display = 'flex';
                    visibleCount++;
                } else {
                    card.style.display = 'none';
                }
            });

            if (noteCount) {
                noteCount.textContent = `(${visibleCount})`;
            }
        });
    }

    const delBtns = document.querySelectorAll('.btn-delete');
    delBtns.forEach(btn => {
        btn.onclick = (e) => {
            if (!confirm('Yakin mau hapus catatan ini?')) {
                e.preventDefault();
                return false;
            }
        };
    });
});
