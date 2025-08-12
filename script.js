function confirmDelete(event) {
    event.preventDefault(); // Stop the default link click
    let userConfirmed = confirm("Are you sure you want to delete this record?");
    if (userConfirmed) {
        let row = event.target.closet('tr');
        if (row){
            row.classList.add('fade-out');
            setTimeout(() => {
                 window.location.href = event.target.href;
            },500);
         }else{
            window.location.href =event.target.href;
         }
        
    }
}

function fadeOutRow(rowId) {
    let row = document.getElementById(rowId);
    row.classList.add('fade-out');
    setTimeout(() => row.remove(), 500); // Remove after animation
}


document.addEventListener('DOMContentLoaded', () => {
    let form = document.getElementById('myForm');
    if (form) {
        form.addEventListener('submit', function(e) {
            let nameField = document.getElementById('name');
            let emailField = document.getElementById('email');

            if (!nameField.value.trim() || !emailField.value.trim()) {
                e.preventDefault();
                alert("Please fill in all fields.");
            }
        });
    }
});
