const copyBtn = document.getElementById("copy-btn");
// const textToCopy = document.getElementById("pass-content").textContent;
const notification = document.getElementById("notification");
const generatepass = document.getElementById("generate-password");
const message = "Password copied to clipboard";
const passcontent = document.getElementById("pass-content");

copyBtn.addEventListener("click", (e) => {
  e.preventDefault();
  const textToCopy = document.getElementById("pass-content").textContent;
  navigator.clipboard
    .writeText(textToCopy)
    .then(() => {
      notification.textContent = message;
      notification.style.opacity = 1;
      setTimeout(() => {
        notification.style.opacity = 0;
      }, 3000); // fade out after 3 seconds
    })
    .catch((error) => {
      console.error(`Could not copy text: ${error}`);
    });
});

generatepass.addEventListener("click", (e) => {
  e.preventDefault();
  if (
    $("input[name='length']").val() < 5 ||
    $("input[name='length']").val() > 18
  ) {
    alert("The length should be between 5 and 15!");
    return;
  }
  $.ajax({
    method: "POST",
    url: "/",
    credentials: "same-origin",
    headers: {
      "X-Requested-With": "XMLHttpRequest",
      // "X-CSRFToken": getCookie("csrftoken"),
    },
    data: {
      length: $("input[name='length']").val(),
      uppercase: $("input[name='uppercase']").is(":checked"),
      lowercase: $("input[name='lowercase']").is(":checked"),
      numbers: $("input[name='numbers']").is(":checked"),
      symbols: $("input[name='symbols']").is(":checked"),
    },
    dataType: "json",
    success: function (data) {
      passcontent.textContent = data.data;
      const newtext = document.getElementById("pass-content").textContent;

      newtext = data.data;
    },
    error: function (response) {
      console.log(response);
    },
  });
});
