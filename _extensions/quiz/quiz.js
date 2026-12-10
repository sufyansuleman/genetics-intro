// Quiz behavior: radiogroup with roving tabindex, instant per-option feedback.
(function () {
  function init(quiz) {
    var choices = Array.prototype.slice.call(quiz.querySelectorAll(".quiz-choice"));
    var status = quiz.querySelector(".quiz-status");
    var retry = quiz.querySelector(".quiz-retry");
    var okLabel = quiz.getAttribute("data-label-correct");
    var badLabel = quiz.getAttribute("data-label-incorrect");

    function feedbackOf(btn) {
      return document.getElementById(btn.getAttribute("aria-describedby"));
    }

    function select(btn) {
      var correct = btn.getAttribute("data-correct") === "true";
      choices.forEach(function (c) {
        var on = c === btn;
        c.setAttribute("aria-checked", on ? "true" : "false");
        c.tabIndex = on ? 0 : -1;
        c.classList.remove("is-correct", "is-incorrect");
        var fb = feedbackOf(c);
        if (fb && !on) fb.hidden = true;
      });
      btn.classList.add(correct ? "is-correct" : "is-incorrect");
      var fb = feedbackOf(btn);
      if (fb) {
        var tag = fb.querySelector(".quiz-verdict");
        if (!tag) {
          tag = document.createElement("strong");
          tag.className = "quiz-verdict";
          fb.insertBefore(tag, fb.firstChild);
        }
        tag.textContent = (correct ? "✓ " : "✗ ") + (correct ? okLabel : badLabel) + ". ";
        // Feedback text often starts with the same word ("Correct."); drop it so it is not shown twice.
        var label = (correct ? okLabel : badLabel) + ".";
        var first = tag.nextSibling;
        while (first && first.nodeType !== 3 && !first.textContent.trim()) first = first.nextSibling;
        if (first && first.nodeType === 3 && first.textContent.trim().indexOf(label) === 0) {
          first.textContent = first.textContent.replace(/^\s*/, "").slice(label.length).replace(/^\s*/, "");
        }
        fb.className = "quiz-feedback " + (correct ? "is-correct" : "is-incorrect");
        fb.hidden = false;
        if (status) status.textContent = (correct ? okLabel : badLabel) + ". " + fb.textContent.replace(tag.textContent, "");
      }
      if (retry) retry.hidden = false;
    }

    function reset() {
      choices.forEach(function (c, i) {
        c.setAttribute("aria-checked", "false");
        c.tabIndex = i === 0 ? 0 : -1;
        c.classList.remove("is-correct", "is-incorrect");
        var fb = feedbackOf(c);
        if (fb) fb.hidden = true;
      });
      if (status) status.textContent = "";
      retry.hidden = true;
      choices[0].focus();
    }

    function move(from, step) {
      var i = (choices.indexOf(from) + step + choices.length) % choices.length;
      choices[i].focus();
      select(choices[i]);
    }

    choices.forEach(function (c) {
      c.addEventListener("click", function () { select(c); });
      c.addEventListener("keydown", function (e) {
        if (e.key === "ArrowDown" || e.key === "ArrowRight") { e.preventDefault(); move(c, 1); }
        else if (e.key === "ArrowUp" || e.key === "ArrowLeft") { e.preventDefault(); move(c, -1); }
      });
    });
    if (retry) retry.addEventListener("click", reset);
  }

  function run() {
    Array.prototype.forEach.call(document.querySelectorAll("[data-quiz]"), init);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", run);
  else run();
})();
