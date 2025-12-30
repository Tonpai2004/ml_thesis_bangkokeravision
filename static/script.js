document.addEventListener('DOMContentLoaded', () => {
    const fileInput = document.getElementById('fileInput');
    const previewContainer = document.getElementById('previewContainer');
    const uploadForm = document.getElementById('uploadForm');
    const loadingOverlay = document.getElementById('loadingOverlay');
    const resultModal = document.getElementById('resultModal');
    const closeModal = document.querySelector('.close-btn');
    const dropZone = document.getElementById('dropZone');
    const locationSelect = document.getElementById('locationSelect');

    // 1. Handle File Preview
    fileInput.addEventListener('change', (e) => {
        const file = e.target.files[0];
        if (file) {
            displayPreview(file);
        }
    });

    // 2. Drag and Drop functionality
    dropZone.addEventListener('click', (e) => {
        if (e.target.id === 'dropZone' || e.target.classList.contains('upload-arrow')) {
            fileInput.click();
        }
    });

    dropZone.addEventListener('dragover', (e) => {
        e.preventDefault();
        dropZone.style.backgroundColor = '#EAE7DB';
    });

    dropZone.addEventListener('dragleave', (e) => {
        e.preventDefault();
        dropZone.style.backgroundColor = '';
    });

    dropZone.addEventListener('drop', (e) => {
        e.preventDefault();
        dropZone.style.backgroundColor = '';
        
        const file = e.dataTransfer.files[0];
        if (file && file.type.startsWith('image/')) {
            fileInput.files = e.dataTransfer.files;
            displayPreview(file);
        }
    });

    // Helper function to display preview
    function displayPreview(file) {
        const reader = new FileReader();
        reader.onload = (e) => {
            previewContainer.innerHTML = `<img src="${e.target.result}" alt="Preview">`;
        };
        reader.readAsDataURL(file);
    }

    // 3. Handle Form Submission
    uploadForm.addEventListener('submit', async (e) => {
        e.preventDefault();

        // Validate
        if (!fileInput.files[0]) {
            alert("กรุณาเลือกรูปภาพก่อน / Please select a photo first.");
            return;
        }

        if (!locationSelect.value) {
            alert("กรุณาเลือกสถานที่ก่อน / Please choose a location first.");
            return;
        }

        // Show Loading
        loadingOverlay.classList.remove('hidden');

        const formData = new FormData(uploadForm);

        try {
            const response = await fetch('/process', {
                method: 'POST',
                body: formData
            });

            const data = await response.json();

            if (response.ok) {
                // Update Modal Content
                document.getElementById('resultImage').src = data.image;
                document.getElementById('modalLocationName').textContent = data.location_name;
                document.getElementById('modalDescription').textContent = data.description;
                
                // Show Modal
                resultModal.classList.remove('hidden');
            } else {
                alert("เกิดข้อผิดพลาด / Error: " + data.error);
            }

        } catch (error) {
            console.error("Error:", error);
            alert("เกิดข้อผิดพลาดในการเชื่อมต่อ / Connection error occurred.");
        } finally {
            loadingOverlay.classList.add('hidden');
        }
    });

    // 4. Close Modal
    closeModal.addEventListener('click', () => {
        resultModal.classList.add('hidden');
    });

    window.addEventListener('click', (e) => {
        if (e.target === resultModal) {
            resultModal.classList.add('hidden');
        }
    });

    // 5. Keyboard support for modal
    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape' && !resultModal.classList.contains('hidden')) {
            resultModal.classList.add('hidden');
        }
    });
});