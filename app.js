document.addEventListener('DOMContentLoaded', () => {
  const uploadForm = document.getElementById('uploadForm');
  const imageInput = document.getElementById('imageInput');
  const resultSection = document.getElementById('resultSection');
  const plateResult = document.getElementById('licensePlateResult');
  const violationResult = document.getElementById('violationResult');
  const errorMessage = document.getElementById('errorMessage');

  uploadForm.addEventListener('submit', async (e) => {
    e.preventDefault();

    const formData = new FormData();
    formData.append('image', imageInput.files[0]);

    try {
      const response = await fetch('/upload', {
        method: 'POST',
        body: formData
      });

      const data = await response.json();

      if (!response.ok || data.error) {
        errorMessage.classList.remove('hidden');
        resultSection.classList.add('hidden');
        return;
      }

      // Clear and show results
      plateResult.innerHTML = '';
      violationResult.innerHTML = '';

      data.plates.forEach(p => {
        const div = document.createElement('div');
        div.textContent = `Plate: ${p.plate_text}`;
        plateResult.appendChild(div);
      });

      data.violations.forEach(v => {
        const div = document.createElement('div');
        div.textContent = `${v.label} (Confidence: ${v.confidence.toFixed(2)})`;
        violationResult.appendChild(div);
      });

      errorMessage.classList.add('hidden');
      resultSection.classList.remove('hidden');

    } catch (err) {
      console.error('Error:', err);
      errorMessage.classList.remove('hidden');
      resultSection.classList.add('hidden');
    }
  });
});
