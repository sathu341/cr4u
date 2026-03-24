let form = document.getElementById('registerForm');

form.addEventListener('submit', function (e) {

    let isvalid = true;

    e.preventDefault();


    let username = document.getElementById('username').value.trim();
    let email = document.getElementById('email').value.trim();
    alert(email)
    let role = document.getElementById('role').value;
    let password = document.getElementById('password').value.trim();
    let password2 = document.getElementById('password2').value.trim();


    let usernameError = document.getElementById('usernameError');
    let emailError = document.getElementById('emailError');
    let roleError = document.getElementById('roleError');
    let passwordError = document.getElementById('passwordError');
    let password2Error = document.getElementById('password2Error');


    usernameError.innerText = "";
    emailError.innerText = "";
    roleError.innerText = "";
    passwordError.innerText = "";
    password2Error.innerText = "";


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


    let emailPattern = /^(([^<>()[\]\\.,;:\s@"]+(\.[^<>()[\]\\.,;:\s@"]+)*)|.(".+"))@((\[[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\])|(([a-z\-0-9]+\.)+[a-z]{2,}))$/;

    if (email === "") {
        emailError.innerText = "Email should not be empty";
        isvalid = false;
    }
    else if (!emailPattern.test(email)) {
        emailError.innerText = "Enter a valid email address";
        isvalid = false;
    }


    if (role === "") {
        roleError.innerText = "Please select a role";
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


    if (password2 === "") {
        password2Error.innerText = "Please confirm your password";
        isvalid = false;
    }
    else if (password !== password2) {
        password2Error.innerText = "Passwords do not match";
        isvalid = false;
    }


    if (isvalid) {
        form.submit();
    }

});