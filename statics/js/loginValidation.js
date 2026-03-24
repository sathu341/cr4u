let form = document.getElementById('loginForm');

form.addEventListener('submit', function (e) {

    let isvalid = true;

    e.preventDefault();  


    let username = document.getElementById('username').value.trim();
    let password = document.getElementById('password').value.trim();


    let usernameError = document.getElementById('usernameError');
    let passwordError = document.getElementById('passwordError');


    usernameError.innerText = "";
    passwordError.innerText = "";


    let usernamePattern = /^[A-Za-z0-9_]+$/;

    if (username === "") {
        usernameError.innerText = "Username should not be empty";
        isvalid = false;
    }
    else if (username.length < 3) {
        usernameError.innerText = "Username must be at least 3 characters";
        isvalid = false;
    }
    else if (!usernamePattern.test(username)) {
        usernameError.innerText = "Username can contain only letters, numbers and underscore";
        isvalid = false;
    }


    if (password === "") {
        passwordError.innerText = "Password should not be empty";
        isvalid = false;
    }
    else if (password.length < 6) {
        passwordError.innerText = "Password must be at least 6 characters";
        isvalid = false;
    }


    if (isvalid) {
        form.submit();  
    }

});