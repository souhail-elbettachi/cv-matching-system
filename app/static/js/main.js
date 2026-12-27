const form = document.getElementById('uploadForm');
const btn = document.getElementById('btnSubmit');
const result = document.getElementById('result');
const error = document.getElementById('error');

form.addEventListener('submit', async (e) => {
    e.preventDefault();
    btn.disabled = true;
    btn.textContent = 'Analyse en cours...';
    result.classList.add('hidden');
    error.classList.add('hidden');

    try {
        const response = await fetch('/analyze', { method: 'POST', body: new FormData(form) });
        const data = await response.json();
        if (!response.ok) throw new Error(data.error);

        document.getElementById('scoreValue').textContent = data.match_score;
        document.getElementById('scoreMessage').textContent = data.message;
        document.getElementById('commonTerms').textContent = data.common_terms.join(', ') || 'aucun';
        document.getElementById('missingTerms').textContent = data.missing_terms.join(', ') || 'aucun';
        result.classList.remove('hidden');
    } catch (err) {
        error.textContent = err.message || 'Une erreur est survenue.';
        error.classList.remove('hidden');
    } finally {
        btn.disabled = false;
        btn.textContent = 'Analyser le Match';
    }
});
