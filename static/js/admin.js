/**
 * Eco Cycle Tech — Admin Dashboard JavaScript
 * Handles: image lightbox modal
 */

document.addEventListener("DOMContentLoaded", () => {

  const modal      = document.getElementById("img-modal");
  const modalImg   = document.getElementById("modal-img");
  const closeBtn   = document.getElementById("modal-close");

  // ── Open modal when thumbnail is clicked ────────────────────────
  document.querySelectorAll(".waste-thumb").forEach((img) => {
    img.addEventListener("click", () => {
      modalImg.src = img.src;
      modal.classList.add("active");
    });
  });

  // ── Close modal ─────────────────────────────────────────────────
  function closeModal() {
    modal.classList.remove("active");
    modalImg.src = "";
  }

  if (closeBtn) closeBtn.addEventListener("click", closeModal);

  // Close on backdrop click
  modal.addEventListener("click", (e) => {
    if (e.target === modal) closeModal();
  });

  // Close with Escape key
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") closeModal();
  });

});
