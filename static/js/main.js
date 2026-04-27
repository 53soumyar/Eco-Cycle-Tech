/**
 * Eco Cycle Tech — Frontend JavaScript
 * Handles: image preview, drag-and-drop, file validation
 */

document.addEventListener("DOMContentLoaded", () => {

  const fileInput   = document.getElementById("image-input");
  const uploadZone  = document.getElementById("upload-zone");
  const preview     = document.getElementById("image-preview");
  const previewImg  = document.getElementById("preview-img");
  const previewName = document.getElementById("preview-name");

  if (!fileInput) return; // Not on the submission page

  // ── File validation constants ───────────────────────────────────
  const ALLOWED_TYPES = ["image/jpeg", "image/jpg", "image/png"];
  const MAX_SIZE_MB   = 5;
  const MAX_SIZE_BYTES = MAX_SIZE_MB * 1024 * 1024;

  // ── Handle file selection ───────────────────────────────────────
  fileInput.addEventListener("change", () => {
    const file = fileInput.files[0];
    if (file) handleFile(file);
  });

  // ── Drag-and-Drop support ───────────────────────────────────────
  uploadZone.addEventListener("dragover", (e) => {
    e.preventDefault();
    uploadZone.classList.add("dragover");
  });

  uploadZone.addEventListener("dragleave", () => {
    uploadZone.classList.remove("dragover");
  });

  uploadZone.addEventListener("drop", (e) => {
    e.preventDefault();
    uploadZone.classList.remove("dragover");
    const file = e.dataTransfer.files[0];
    if (file) {
      // Update the file input so it gets submitted with the form
      const dt = new DataTransfer();
      dt.items.add(file);
      fileInput.files = dt.files;
      handleFile(file);
    }
  });

  // ── File handler ────────────────────────────────────────────────
  function handleFile(file) {
    // Validate type
    if (!ALLOWED_TYPES.includes(file.type)) {
      showAlert("Only JPG, JPEG, and PNG files are allowed.");
      clearPreview();
      return;
    }

    // Validate size
    if (file.size > MAX_SIZE_BYTES) {
      showAlert(`File is too large. Maximum size is ${MAX_SIZE_MB}MB.`);
      clearPreview();
      return;
    }

    // Show preview
    const reader = new FileReader();
    reader.onload = (e) => {
      previewImg.src  = e.target.result;
      previewName.textContent = `${file.name} (${formatSize(file.size)})`;
      preview.style.display = "block";
    };
    reader.readAsDataURL(file);
  }

  function clearPreview() {
    fileInput.value   = "";
    preview.style.display = "none";
  }

  function formatSize(bytes) {
    return bytes < 1024 * 1024
      ? `${(bytes / 1024).toFixed(1)} KB`
      : `${(bytes / (1024 * 1024)).toFixed(2)} MB`;
  }

  function showAlert(msg) {
    // Simple inline alert — replace with a custom toast if preferred
    alert(msg);
  }

});
