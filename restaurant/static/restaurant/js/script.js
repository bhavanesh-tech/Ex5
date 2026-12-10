document.addEventListener("DOMContentLoaded", function () {
  var buttons = document.querySelectorAll(".filter-btn");
  var cards = document.querySelectorAll(".menu-card");

  buttons.forEach(function (button) {
    button.addEventListener("click", function () {
      var chosen = button.getAttribute("data-filter");
      buttons.forEach(function (b) {
        b.classList.remove("active");
      });
      button.classList.add("active");

      cards.forEach(function (card) {
        var category = card.getAttribute("data-category");
        card.style.display = chosen === "All" || category === chosen ? "block" : "none";
      });
    });
  });
});
