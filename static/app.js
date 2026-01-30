(() => {
  const form = document.getElementById("predict-form");
  const loading = document.getElementById("loading");
  if (!form || !loading) return;

  form.addEventListener("submit", () => {
    loading.classList.remove("hidden");
    loading.classList.add("flex");
  });
})();
