document.addEventListener("DOMContentLoaded", function () {

    const fileInput = document.getElementById("food_image");
    const uploadArea = document.getElementById("uploadArea");

    const placeholder =
        document.getElementById("uploadPlaceholder");

    const preview =
        document.getElementById("imagePreview");

    const fileInfo =
        document.getElementById("fileInfo");

    const analyzeBtn =
        document.getElementById("analyzeBtn");

    const scannerForm =
        document.getElementById("scannerForm");


    // ==========================================
    // CLICK UPLOAD AREA
    // ==========================================

    if (uploadArea && fileInput) {

        uploadArea.addEventListener(
            "click",
            function () {

                fileInput.click();

            }
        );

    }


    // ==========================================
    // FILE SELECTED
    // ==========================================

    if (fileInput) {

        fileInput.addEventListener(
            "change",
            function () {

                const file = this.files[0];

                if (!file) {
                    return;
                }


                // Check file type

                const allowedTypes = [
                    "image/jpeg",
                    "image/png",
                    "image/webp"
                ];


                if (!allowedTypes.includes(file.type)) {

                    alert(
                        "Please select a JPG, PNG or WEBP image."
                    );

                    fileInput.value = "";

                    return;
                }


                // Check size

                const maxSize =
                    5 * 1024 * 1024;


                if (file.size > maxSize) {

                    alert(
                        "Image size must be less than 5 MB."
                    );

                    fileInput.value = "";

                    return;
                }


                // Show preview

                const reader =
                    new FileReader();


                reader.onload =
                    function (event) {

                        preview.src =
                            event.target.result;

                        preview.style.display =
                            "block";

                        placeholder.style.display =
                            "none";

                    };


                reader.readAsDataURL(file);


                // Show file info

                const sizeMB =
                    (file.size / 1024 / 1024)
                    .toFixed(2);


                fileInfo.textContent =
                    `${file.name} • ${sizeMB} MB`;

            }
        );

    }


    // ==========================================
    // FORM SUBMIT
    // ==========================================

    if (scannerForm) {

        scannerForm.addEventListener(
            "submit",
            function () {

                analyzeBtn.disabled = true;

                analyzeBtn.textContent =
                    "🧠 Analyzing your food...";

            }
        );

    }

});