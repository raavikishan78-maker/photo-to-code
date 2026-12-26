const form = document.querySelector("form");
const file = document.querySelector('input[type="file"]');
const button = document.querySelector("button");

document.querySelectorAll('input[name="mode"]').forEach(option => {
    option.addEventListener("change", () => {
        file.value = "";
        file.accept = option.value.includes("video")
            ? "video/*" : "image/*";
    });
});

file.accept = "image/*";

form.addEventListener("submit", () => {
    button.innerText = "Generating ASCII Art...";
    button.disabled = true;
});